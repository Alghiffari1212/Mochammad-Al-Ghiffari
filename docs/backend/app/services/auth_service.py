from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    hash_password,
    verify_password,
)
from app.models.db_models import User
from app.models.schemas import (
    LoginRequest,
    SignupRequest,
    TokenPairResponse,
    UserCreateRequest,
    UserResponse,
    UserUpdateRequest,
)
from app.repositories.user_repository import UserRepository

settings = get_settings()


class AuthService:
    """Lapisan logika bisnis autentikasi JWT (OAuth2 Password Flow) dan manajemen akun."""

    def __init__(self, db: Session):
        self.repo = UserRepository(db)

    def _build_token_pair(self, user: User) -> TokenPairResponse:
        access_token = create_access_token(subject=str(user.id), role=user.role)
        refresh_token = create_refresh_token(subject=str(user.id), role=user.role)
        return TokenPairResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="bearer",
            expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
            user=UserResponse.model_validate(user),
        )

    def signup(self, payload: SignupRequest) -> TokenPairResponse:
        if self.repo.get_by_username(payload.username):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Username '{payload.username}' sudah terdaftar.",
            )
        if self.repo.get_by_email(payload.email):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Email '{payload.email}' sudah terdaftar.",
            )
        new_user = User(
            name=payload.name,
            username=payload.username,
            email=payload.email,
            password_hash=hash_password(payload.password),
            role=payload.role.value,
            is_active=True,
        )
        saved = self.repo.create(new_user)
        return self._build_token_pair(saved)

    def login(self, payload: LoginRequest) -> TokenPairResponse:
        user = self.repo.get_by_username(payload.username) or self.repo.get_by_email(payload.username)
        if not user or not verify_password(payload.password, user.password_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Username/email atau kata sandi salah.",
            )
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Akun pengguna berstatus nonaktif.",
            )
        return self._build_token_pair(user)

    def refresh(self, refresh_token: str) -> TokenPairResponse:
        claims = decode_token(refresh_token, expected_type="refresh")
        user_id = int(claims["sub"])
        user = self.repo.get_by_id(user_id)
        if not user or not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Refresh token tidak valid atau pengguna tidak aktif.",
            )
        return self._build_token_pair(user)

    def create_user_by_admin(self, payload: UserCreateRequest) -> User:
        if self.repo.get_by_username(payload.username):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Username '{payload.username}' sudah digunakan.",
            )
        user = User(
            name=payload.name,
            username=payload.username,
            email=payload.email,
            password_hash=hash_password(payload.password),
            role=payload.role.value,
            is_active=payload.is_active,
        )
        return self.repo.create(user)

    def update_user_by_admin(self, user_id: int, payload: UserUpdateRequest) -> User:
        user = self.repo.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Pengguna tidak ditemukan.")
        if payload.name is not None:
            user.name = payload.name
        if payload.role is not None:
            user.role = payload.role.value
        if payload.is_active is not None:
            user.is_active = payload.is_active
        if payload.password is not None:
            user.password_hash = hash_password(payload.password)
        return self.repo.update(user)
