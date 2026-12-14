# PROMPT LOG & EVALUASI AI — PERTEMUAN 06 (`ptm-06-prompt-log.md`)

**Proyek:** Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI  
**Pertemuan:** 06 — Implementasi Backend API, Validasi Masukan, Autentikasi JWT, dan Keamanan OWASP API  
**Mahasiswa:** Mochammad Al Ghiffari (`2395114040`)  
**Tanggal:** 15 Desember 2026

---

## 1. Log Wajib Penggunaan Prompt AI (Isian LKP-PTM-06 Bagian F)

| No | Target Prompt | Alat AI & Versi | Ringkasan Prompt | Kualitas Output (1–5) | Revisi Manual |
| :-: | :--- | :--- | :--- | :-: | :--- |
| 1 | **D.1 Scaffold Modular** | Gemini (Web Assistant, Des 2026) | Membangun arsitektur backend FastAPI modular 3 lapisan (`routers/`, `services/`, `repositories/`, `models/`, `core/`) beserta konfigurasi session SQLAlchemy auto-close dan `.env.example` yang selaras dengan `openapi.yaml` & `erd.md` (PTM-05). | 5 | Memisahkan `db_models.py` (SQLAlchemy ORM) dan `schemas.py` (Pydantic v2) serta memastikan tidak ada logika bisnis yang bocor di dalam file router. |
| 2 | **D.2 Autentikasi JWT** | Gemini (Web Assistant, Des 2026) | Mengimplementasikan autentikasi OAuth2 Password Flow dengan `passlib[bcrypt]`, penerbitan JWT Access Token (30 menit) & Refresh Token (7 hari), serta endpoint `POST /auth/signup`, `POST /auth/login`, `POST /auth/refresh`, dan `GET /auth/me`. | 5 | Menambahkan klaim `type` (`"access"` vs `"refresh"`) pada payload JWT agar token refresh tidak bisa disalahgunakan sebagai token akses endpoint terproteksi. |
| 3 | **D.3 Audit OWASP & BOLA** | Gemini (Web Assistant, Des 2026) | Melakukan audit mandiri OWASP API Top 10 (2023) terhadap seluruh router dan service, menutup celah BOLA/IDOR (`HTTP 403`), memvalidasi file upload (`<= 5MB` & MIME whitelist), dan menyusun `owasp-audit.md`. | 5 | Menambahkan regex sanitasi `INJECTION_PATTERNS` pada fungsi `sanitize_ai_text()` untuk mencegah injeksi karakter kontrol maupun *prompt injection* pada endpoint `/predictions/classify`. |
| 4 | **Iterasi Lanjutan (Sinkronisasi & Postman)** | Gemini (Web Assistant, Des 2026) | Menyusun koleksi pengujian terstruktur `docs/postman/postman-collection.json` mencakup skenario sukses (`200/201`) dan skenario kegagalan (`401/403/404/409/422`) serta memverifikasi keterhubungan seluruh dokumen PTM-02 s.d. PTM-06. | 5 | Menambahkan skrip otomatis *Postman Test* (`pm.collectionVariables.set`) untuk menyimpan `access_token` dan `refresh_token` secara dinamis saat login/signup. |

---

## 2. Iterasi & Revisi Prompt AI (Isian LKP-PTM-06 Bagian E.2)

| Prompt | Masalah pada Output AI Pertama | Revisi / Prompt Lanjutan yang Digunakan |
| :--- | :--- | :--- |
| **D.1 Scaffold Modular** | Pada tahap PTM-05 endpoint autentikasi baru mencakup `POST /auth/login`, sedangkan PTM-06 mewajibkan alur penuh `signup`, `login`, `refresh`, dan `GET /auth/me` serta kolom `created_by` pada data penduduk untuk kontrol kepemilikan objek. | Meminta penyelarasan backward-compatible dengan `openapi.yaml` PTM-05 sambil menambahkan endpoint `/auth/signup`, `/auth/refresh`, `/auth/me`, dan relasi `created_by` pada model SQLAlchemy. |
| **D.2 Autentikasi JWT** | Token refresh dan access token memakai struktur klaim yang mirip sehingga berpotensi tertukar saat validasi header `Authorization: Bearer`. | Meminta penambahan klaim `type="access"` dan `type="refresh"` serta pengecekan eksplisit pada fungsi `decode_token(token, expected_type=...)` agar melempar `HTTP 401` jika tipe token tidak sesuai. |
| **D.3 Audit OWASP & BOLA** | Endpoint unggah lampiran surat masuk belum membatasi tipe MIME maupun batas ukuran 5MB, dan input teks AI belum menyaring karakter kontrol ASCII. | Meminta pembuatan helper `validate_upload_file()` (batas `5MB` + MIME whitelist `application/pdf,image/jpeg,image/png`) dan `sanitize_ai_text()` sebelum teks diproses oleh pipeline Nazief-Adriani & K-NN. |

---

## 3. Asumsi Teknis & Keputusan Desain Backend `[ASUMSI-XX]` (Isian LKP-PTM-06 Bagian E.3)

| Kode Asumsi | Isi Asumsi / Keputusan Desain AI | Verifikasi Tim (Diterapkan / Diubah / Ditolak) |
| :--- | :--- | :--- |
| **`ASUMSI-01`** | Stack backend diimplementasikan menggunakan **FastAPI (Python)** + **SQLAlchemy** + **Pydantic v2** dengan default `DATABASE_URL="sqlite:///./earsip_desa.db"` agar dapat langsung dijalankan lokal tanpa konfigurasi server eksternal, namun siap diganti ke PostgreSQL melalui `.env`. | **Diterapkan** — Selaras dengan `models.py` (PTM-05) dan mempermudah pengujian lokal tanpa error. |
| **`ASUMSI-02`** | Pada kontrol Anti-BOLA (`OWASP API1:2023`), `petugas_sekretariat` hanya dapat membaca dan memodifikasi arsip yang dicatatnya sendiri (`created_by == current_user.id`), sedangkan peran `administrator`, `perangkat_desa`, dan `pimpinan` memiliki hak akses lintas arsip sesuai kebutuhan operasional kantor desa. | **Diterapkan** — Menjaga keamanan tingkat objek tanpa menghambat fungsi supervisi dan verifikasi pimpinan desa. |
| **`ASUMSI-03`** | Pipeline inferensi AI pada `ai_service.py` mengimplementasikan *stemming* ringan Nazief-Adriani, pembobotan TF-IDF, *Cosine Similarity*, dan voting mayoritas **K-NN (`K=14`)** secara mandiri (tanpa ketergantungan model berat eksternal) dengan fallback manual otomatis jika korpus kosong atau latensi melebihi `5000 ms`. | **Diterapkan** — Menjamin endpoint `/api/v1/predictions/classify` berjalan stabil, deterministik, dan memenuhi target `NFR-PE-01`. |

---

## 4. Deklarasi Integritas Akademik & Penggunaan AI

> *"Saya memahami seluruh isi tugas ini, mengerjakan secara mandiri sesuai panduan, dan menggunakan AI sebagai alat bantu yang dideklarasikan secara jujur."*
>
> * **Nama Lengkap & NIM:** Mochammad Al Ghiffari (`2395114040`)
> * **Tanggal:** 15 Desember 2026
