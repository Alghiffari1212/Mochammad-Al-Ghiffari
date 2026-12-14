# LAPORAN AUDIT KEAMANAN OWASP API SECURITY TOP 10 (2023)

**Proyek:** Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI  
**Pertemuan:** 06 — Implementasi Backend API, Validasi Masukan, Autentikasi JWT, dan Keamanan OWASP API  
**Mahasiswa:** Mochammad Al Ghiffari (NIM: 2395114040)  
**Keterlacakan Dokumen:** Terhubung dengan `srs.md` (`NFR-SEC-01..03`), `lld-awal.md` (PTM-04), serta `openapi.yaml` & `erd.md` (PTM-05)

---

## 1. Ringkasan Eksekutif & Keterkaitan Arsitektur

Audit keamanan mandiri dilakukan terhadap seluruh lapisan backend modular (`routers/` → `services/` → `repositories/`) sebelum pengumpulan kode. Fokus utama audit mencakup pencegahan **Broken Object Level Authorization (API1:2023)** pada resource bernomor ID (`/incoming-mails/{mail_id}`, `/citizens/{citizen_id}`, `/certificates/{certificate_id}`), penguatan **Broken Authentication (API2:2023)** dengan skema OAuth2 Password Flow + JWT Token Pair, mitigasi **Unrestricted Resource Consumption (API4:2023)** pada unggahan berkas, serta sanitasi input **AI Inference** terhadap karakter injeksi dan *prompt injection*.

---

## 2. Tabel Audit OWASP API Security Top 10 (2023)

| Endpoint / Komponen | Kerentanan OWASP | Tingkat Risiko | Kode Patch / Kontrol Pengaman | Status Verifikasi |
| :--- | :--- | :---: | :--- | :---: |
| `GET/PATCH /api/v1/incoming-mails/{mail_id}`<br>`PUT /api/v1/citizens/{citizen_id}`<br>`GET /api/v1/certificates/{certificate_id}/print` | **API1:2023** — Broken Object Level Authorization (BOLA / IDOR) | **Tinggi** | Penambahan helper `_check_object_access()` pada `MailService`, `CitizenService`, dan `CertificateService` yang memverifikasi `resource.created_by == current_user.id` (kecuali peran `administrator`/`pimpinan`/`perangkat_desa`) dan melempar `HTTP 403 Forbidden`. | **Terverifikasi (Lulus Uji 403)** |
| `POST /api/v1/auth/signup`<br>`POST /api/v1/auth/login`<br>`POST /api/v1/auth/refresh`<br>`GET /api/v1/auth/me` | **API2:2023** — Broken Authentication | **Tinggi** | Hashing sandi menggunakan `passlib[bcrypt]` dengan salt unik; JWT Access Token berumur 30 menit + Refresh Token 7 hari; pemisahan klaim `type="access"` vs `type="refresh"`; tanpa menyisipkan `password_hash` dalam payload JWT. | **Terverifikasi (Lulus Uji 200/401)** |
| `UserResponse` (`schemas.py`) & `config.py` | **API3:2023** — Broken Object Property Level Authorization & Secret Exposure | **Sedang** | Penyaringan skema output via Pydantic `UserResponse` sehingga `password_hash` tidak pernah dikembalikan; seluruh rahasia (`SECRET_KEY`, `DATABASE_URL`) dimuat lewat `pydantic-settings` dari `.env`. | **Terverifikasi** |
| `POST /api/v1/incoming-mails/{mail_id}/attachment` | **API4:2023** — Unrestricted Resource Consumption | **Tinggi** | Middleware helper `validate_upload_file()` membatasi ukuran berkas maksimal **5 MB** (`MAX_FILE_SIZE_MB=5`) dan menerapkan *MIME whitelisting* (`application/pdf`, `image/jpeg`, `image/png`). | **Terverifikasi (Lulus Uji 413/422)** |
| `POST /api/v1/predictions/classify` & `POST /api/v1/training-datasets` | **AI Input Sanitization** — Prompt / Control Character & XSS Injection | **Sedang** | Fungsi `sanitize_ai_text()` melakukan HTML escaping, menghapus karakter kontrol ASCII (`0x00–0x1F`), memblokir pola *prompt injection* (`ignore previous instructions`, `system:`), dan membatasi panjang teks (`<= 15.000` karakter). | **Terverifikasi** |

---

## 3. Cuplikan Kode Patch Konkret (Minimal Diff)

### A. Patch Anti-BOLA pada Layanan Surat Masuk (`backend/app/services/mail_service.py`)

```python
class MailService:
    def _check_object_access(self, mail: SuratMasuk, current_user: User) -> None:
        """OWASP API1:2023 Anti-BOLA: verifikasi kepemilikan objek sebelum baca/ubah."""
        privileged_roles = {"administrator", "pimpinan", "perangkat_desa"}
        if current_user.role not in privileged_roles and mail.created_by != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Akses ditolak (Anti-BOLA): Anda tidak memiliki kepemilikan atas dokumen surat ini.",
            )

    def get_mail_detail(self, mail_id: int, current_user: User) -> SuratMasuk:
        mail = self.repo.get_by_id(mail_id)
        if not mail:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Surat masuk tidak ditemukan.")
        self._check_object_access(mail, current_user)
        return mail
```

### B. Helper Sanitasi Teks AI & Validasi File Upload (`backend/app/core/security.py`)

```python
INJECTION_PATTERNS = [
    r"(?i)ignore\s+(all\s+)?previous\s+instructions",
    r"(?i)system\s*:\s*",
    r"(?i)<script.*?>.*?</script>",
    r"(?i)javascript\s*:",
    r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]",
]

def sanitize_ai_text(raw_text: str, max_length: int = 15000) -> str:
    if raw_text is None:
        return ""
    cleaned = html.escape(raw_text, quote=False)
    for pattern in INJECTION_PATTERNS:
        cleaned = re.sub(pattern, " ", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()[:max_length]

async def validate_upload_file(file: UploadFile) -> bytes:
    if file.content_type not in settings.allowed_mime_list:
        raise HTTPException(status_code=422, detail="Tipe MIME file tidak diizinkan.")
    content = await file.read()
    if len(content) > settings.max_file_size_bytes:
        raise HTTPException(status_code=413, detail="Ukuran berkas melebihi 5 MB.")
    await file.seek(0)
    return content
```
