from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.db_models import User
from app.models.schemas import (
    LoginRequest,
    RefreshTokenRequest,
    SignupRequest,
    TokenPairResponse,
    UserResponse,
)
from app.services.auth_service import AuthService

router = APIRouter(prefix="/api/v1/auth", tags=["Auth"])


@router.post("/signup", response_model=TokenPairResponse, status_code=status.HTTP_201_CREATED)
def signup(payload: SignupRequest, db: Session = Depends(get_db)):
    """Registrasi akun baru dengan hashing password bcrypt dan penerbitan JWT token pair."""
    return AuthService(db).signup(payload)


@router.post("/login", response_model=TokenPairResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    """Autentikasi pengguna dan penerbitan Access Token (30 menit) + Refresh Token (7 hari)."""
    return AuthService(db).login(payload)


@router.post("/refresh", response_model=TokenPairResponse)
def refresh_token(payload: RefreshTokenRequest, db: Session = Depends(get_db)):
    """Memperbarui pasangan JWT token menggunakan Refresh Token yang valid."""
    return AuthService(db).refresh(payload.refresh_token)


@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    """Mengambil profil pengguna yang sedang terautentikasi (Protected Route)."""
    return current_user
