from datetime import datetime, date, timezone
from sqlalchemy import (
    Boolean,
    Column,
    Date,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    JSON,
    String,
    Text,
)
from sqlalchemy.orm import relationship
from app.core.database import Base


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(120), unique=True, index=True, nullable=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(30), nullable=False, default="petugas_sekretariat")
    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=utcnow, onupdate=utcnow)

    created_mails = relationship("SuratMasuk", foreign_keys="SuratMasuk.created_by", back_populates="creator")
    verified_mails = relationship("SuratMasuk", foreign_keys="SuratMasuk.verified_by", back_populates="verifier")


class DatasetLatih(Base):
    __tablename__ = "dataset_latih"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    kode_dokumen = Column(String(50), unique=True, index=True, nullable=False)
    teks_mentah = Column(Text, nullable=False)
    teks_preprocessed = Column(Text, nullable=False)
    kategori = Column(String(30), nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, default=utcnow)


class SuratMasuk(Base):
    __tablename__ = "surat_masuk"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nomor_surat = Column(String(100), unique=True, index=True, nullable=False)
    tanggal_surat = Column(Date, nullable=False)
    tanggal_diterima = Column(Date, nullable=False)
    pengirim = Column(String(150), nullable=False)
    perihal = Column(String(255), nullable=False)
    teks_surat = Column(Text, nullable=True)
    file_path = Column(String(255), nullable=True)
    kategori_ai = Column(String(30), nullable=True)
    skor_confidence = Column(Float, nullable=True)
    kategori_final = Column(String(30), nullable=True)
    status_verifikasi = Column(String(30), nullable=False, default="PENDING")
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    verified_by = Column(Integer, ForeignKey("users.id"), nullable=True)
    verified_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=utcnow, onupdate=utcnow)

    creator = relationship("User", foreign_keys=[created_by], back_populates="created_mails")
    verifier = relationship("User", foreign_keys=[verified_by], back_populates="verified_mails")


class Penduduk(Base):
    __tablename__ = "penduduk"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nik = Column(String(16), unique=True, index=True, nullable=False)
    no_kk = Column(String(16), nullable=False)
    nama_lengkap = Column(String(150), nullable=False)
    tempat_lahir = Column(String(100), nullable=False)
    tanggal_lahir = Column(Date, nullable=False)
    jenis_kelamin = Column(String(1), nullable=False)
    alamat = Column(Text, nullable=False)
    rt = Column(String(5), nullable=False)
    rw = Column(String(5), nullable=False)
    agama = Column(String(30), nullable=False)
    status_perkawinan = Column(String(30), nullable=False)
    pekerjaan = Column(String(100), nullable=False)
    status_kependudukan = Column(String(20), nullable=False, default="AKTIF")
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False, default=1)
    created_at = Column(DateTime(timezone=True), nullable=False, default=utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=utcnow, onupdate=utcnow)


class MutasiPenduduk(Base):
    __tablename__ = "mutasi_penduduk"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    penduduk_id = Column(Integer, ForeignKey("penduduk.id"), nullable=False, index=True)
    jenis_mutasi = Column(String(20), nullable=False)
    tanggal_peristiwa = Column(Date, nullable=False)
    keterangan = Column(Text, nullable=False)
    alamat_tujuan = Column(Text, nullable=True)
    recorded_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, default=utcnow)


class SuratKeterangan(Base):
    __tablename__ = "surat_keterangan"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nomor_surat = Column(String(100), unique=True, index=True, nullable=False)
    jenis_surat = Column(String(10), nullable=False)
    penduduk_id = Column(Integer, ForeignKey("penduduk.id"), nullable=False, index=True)
    tanggal_terbit = Column(Date, nullable=False, default=date.today)
    keperluan = Column(String(255), nullable=False)
    data_tambahan = Column(JSON, nullable=True)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=utcnow)


class SystemLog(Base):
    __tablename__ = "system_logs"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    module_name = Column(String(50), nullable=False)
    action_name = Column(String(50), nullable=False)
    latency_ms = Column(Integer, nullable=False)
    status_code = Column(String(30), nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, default=utcnow)
