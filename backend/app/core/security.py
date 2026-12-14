import re
import html
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional

from fastapi import Depends, HTTPException, UploadFile, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.database import get_db

settings = get_settings()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

# Pola berbahaya untuk sanitasi input AI (Prompt Injection / Script / Control Characters)
INJECTION_PATTERNS = [
    r"(?i)ignore\s+(all\s+)?previous\s+instructions",
    r"(?i)system\s*:\s*",
    r"(?i)<script.*?>.*?</script>",
    r"(?i)javascript\s*:",
    r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]",
]


def hash_password(plain_password: str) -> str:
    """Meng-hash kata sandi menggunakan bcrypt dengan salt otomatis (NFR-SEC-03)."""
    return pwd_context.hash(plain_password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Memverifikasi kata sandi plaintext terhadap bcrypt hash."""
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(subject: str, role: str, extra_claims: Optional[Dict[str, Any]] = None) -> str:
    """Membuat JWT Access Token berdurasi singkat (default 30 menit). Dilarang menyisipkan data rahasia."""
    now = datetime.now(timezone.utc)
    expire = now + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    payload: Dict[str, Any] = {
        "sub": str(subject),
        "role": role,
        "type": "access",
        "iat": int(now.timestamp()),
        "exp": int(expire.timestamp()),
    }
    if extra_claims:
        for k, v in extra_claims.items():
            if k not in {"password", "password_hash", "secret"}:
                payload[k] = v
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def create_refresh_token(subject: str, role: str) -> str:
    """Membuat JWT Refresh Token berdurasi panjang (default 7 hari)."""
    now = datetime.now(timezone.utc)
    expire = now + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    payload: Dict[str, Any] = {
        "sub": str(subject),
        "role": role,
        "type": "refresh",
        "iat": int(now.timestamp()),
        "exp": int(expire.timestamp()),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def decode_token(token: str, expected_type: str = "access") -> Dict[str, Any]:
    """Memvalidasi signature, expiry, dan tipe token JWT."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Token autentikasi tidak valid atau telah kedaluwarsa.",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        if payload.get("type") != expected_type or not payload.get("sub"):
            raise credentials_exception
        return payload
    except JWTError:
        raise credentials_exception


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    """Dependency protected route untuk mengekstrak pengguna terautentikasi dari Bearer JWT."""
    from app.repositories.user_repository import UserRepository

    payload = decode_token(token, expected_type="access")
    user_id = int(payload["sub"])
    repo = UserRepository(db)
    user = repo.get_by_id(user_id)
    if not user or not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Akun pengguna tidak ditemukan atau dinonaktifkan.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user


def require_roles(allowed_roles: List[str]):
    """Dependency RBAC (BR-12, NFR-SEC-02) untuk membatasi akses berdasarkan peran."""

    def role_checker(current_user=Depends(get_current_user)):
        if current_user.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Akses ditolak. Peran '{current_user.role}' tidak memiliki izin untuk operasi ini.",
            )
        return current_user

    return role_checker


def sanitize_ai_text(raw_text: str, max_length: int = 15000) -> str:
    """Sanitasi input teks fitur AI dari karakter kontrol, tag HTML/script, dan pola prompt injection."""
    if raw_text is None:
        return ""
    cleaned = html.escape(raw_text, quote=False)
    for pattern in INJECTION_PATTERNS:
        cleaned = re.sub(pattern, " ", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned[:max_length]


async def validate_upload_file(file: UploadFile) -> bytes:
    """Validasi upload berkas (OWASP API4:2023): ukuran <= 5MB dan MIME whitelisting."""
    if file.content_type not in settings.allowed_mime_list:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Tipe file '{file.content_type}' tidak diizinkan. Hanya menerima: {', '.join(settings.allowed_mime_list)}.",
        )
    content = await file.read()
    if len(content) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Berkas yang diunggah kosong (0 bytes).",
        )
    if len(content) > settings.max_file_size_bytes:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"Ukuran berkas melebihi batas maksimum {settings.MAX_FILE_SIZE_MB} MB.",
        )
    await file.seek(0)
    return content
