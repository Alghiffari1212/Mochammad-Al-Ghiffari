from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.core.database import Base, engine
from app.routers import (
    ai_router,
    auth_router,
    certificates_router,
    citizens_router,
    incoming_mails_router,
    users_router,
)

settings = get_settings()

# Inisialisasi tabel database sesuai skema ERD PTM-05
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description=(
        "Implementasi Backend Modular 3 Lapisan (Router -> Service -> Repository), "
        "Autentikasi JWT Token Pair, dan Keamanan OWASP API Top 10 (PTM-06)."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)

app.include_router(auth_router.router)
app.include_router(users_router.router)
app.include_router(incoming_mails_router.router)
app.include_router(ai_router.router)
app.include_router(citizens_router.router)
app.include_router(certificates_router.router)


@app.get("/health", tags=["System"])
def health_check():
    return {"status": "ok", "service": settings.APP_NAME, "version": settings.APP_VERSION}
