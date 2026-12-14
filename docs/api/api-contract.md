# DOKUMENTASI KEPUTUSAN DESAIN API (API CONTRACT)

## Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI

**Versi Dokumen:** 1.0 (Pertemuan 05 — Desain REST API & Kontrak Data)  
**Artefak Terkait:** `openapi.yaml`, `erd.md`, `models.py`, `ptm-05-prompt-log.md`  
**Acuan:** `srs.md` (PTM-02), `user-stories.md` (PTM-03), `lld-awal.md` (PTM-04)

---

## 1. Tujuan Dokumen

Dokumen ini menjelaskan keputusan arsitektural dan konvensi desain antarmuka pemrograman aplikasi (REST API) yang dituangkan ke dalam spesifikasi `openapi.yaml` serta skema validasi kontrak data `models.py`. Seluruh rancangan diturunkan langsung dari kebutuhan fungsional berprioritas **Must Have** pada `srs.md` dan `user-stories.md` tanpa menambahkan fitur di luar cakupan prototype.

---

## 2. Keputusan Desain Utama REST API

### 2.1 Konvensi Penamaan Resource & Versioning
* **URI Versioning (`/api/v1`):** Seluruh *endpoint* diawali prefiks `/api/v1` agar perubahan kontrak pada pengembangan lanjutan tidak memutus kompatibilitas klien.
* **Penamaan Resource Kata Benda Jamak (*Plural Nouns*):** Sesuai standar praktik terbaik RESTful dan aturan LKP-PTM-05, penamaan *path* diseragamkan dari nama tabel Indonesia pada LLD awal menjadi resource berbahasa Inggris bentuk jamak yang konsisten:
  * `users` (`/api/v1/users`)
  * `incoming-mails` (`/api/v1/incoming-mails`)
  * `predictions` (`/api/v1/predictions/classify`)
  * `citizens` (`/api/v1/citizens`)
  * `citizen-mutations` (`/api/v1/citizen-mutations`)
  * `certificates` (`/api/v1/certificates`)
* **Metode HTTP Semantik:** Menggunakan `GET` untuk pengambilan/pencarian data, `POST` untuk pembuatan entitas baru maupun eksekusi komputasi inferensi AI (`POST /predictions/classify`), `PUT` untuk pembaruan penuh data penduduk, dan `PATCH` untuk pembaruan parsial status verifikasi kategori surat (`PATCH /incoming-mails/{mail_id}/verify`).

### 2.2 Pemisahan Endpoint Fitur AI & Jalur Fallback (`Tag: AI`)
* Untuk memudahkan pengujian terpisah (`NFR-MAI-01`) serta evaluasi akurasi $\ge 80\%$ pada parameter $K=14$ (`NFR-FS-01`), proses inferensi AI disediakan melalui dua alur yang saling terhubung:
  1. **Alur Terintegrasi (`POST /api/v1/incoming-mails`):** Saat petugas menginput surat masuk, sistem otomatis menjalankan pipeline Text Mining (tokenisasi, stopword removal, stemming Nazief & Adriani, TF-IDF, Cosine Similarity, K-NN $K=14$).
  2. **Alur Inferensi Mandiri (`POST /api/v1/predictions/classify`):** Memungkinkan pengujian model K-NN secara langsung dengan masukan teks mentah tanpa harus menyimpan record surat terlebih dahulu.
* **Kontrak Graceful Fallback (`NFR-PE-01`, `NFR-REL-01`):** Apabila teks surat kosong, dataset latih belum mencapai minimal $14$ dokumen, seluruh nilai *Cosine Similarity* bernilai `0`, atau waktu eksekusi melampaui batas **5000 ms** (`NFR-PE-01`), endpoint AI **tidak memblokir proses kerja petugas**. Respons mengembalikan `is_fallback: true` beserta `fallback_reason` (`EMPTY_TEXT`, `INSUFFICIENT_TRAINING_DATA`, `TIMEOUT_EXCEEDED`, `ZERO_SIMILARITY`) sehingga UI otomatis mengarahkan petugas memilih kategori secara manual (`MANUAL_FALLBACK`).

### 2.3 Keamanan Kontrak Data & Privasi (`NFR-SEC-01` s.d. `NFR-SEC-03`)
* **Penyembunyian Field Sensitif:** Skema respons `UserPublic` secara eksplisit mengecualikan kolom `password_hash` dari tabel `USERS` sehingga kredensial terenkripsi tidak pernah dikirimkan ke sisi klien.
* **Otorisasi RBAC:** Seluruh *endpoint* terproteksi skema `BearerAuth` yang memvalidasi peran pengguna (`administrator`, `petugas_sekretariat`, `perangkat_desa`, `pimpinan`) sebelum menjalankan operasi.
* **Validasi Ketat di Lapisan Kontrak (`models.py`):** Aturan bisnis `BR-09` (NIK tepat 16 digit numerik), `BR-05` ($K=14$), dan rentang `confidence_score` ($0.0\text{--}1.0$) divalidasi langsung pada skema Pydantic sebelum menyentuh lapisan database.

### 2.4 Standarisasi Penanganan Error
Seluruh respons kegagalan menggunakan struktur seragam `ErrorResponse` (`status`, `error_code`, `message`, `details`) dengan pemetaan kode status HTTP yang konsisten:
* `400 Bad Request` (`ERR_INVALID_INPUT`): Payload atau berkas unggahan tidak lengkap.
* `401 Unauthorized` (`ERR_AUTH_FAILED`): Kredensial login salah atau token sesi tidak valid (`FR-AUTH-02`).
* `403 Forbidden` (`ERR_ROLE_DENIED`): Peran pengguna tidak memiliki hak akses pada *endpoint* terkait (`FR-AUTH-03`).
* `404 Not Found` (`ERR_RESOURCE_NOT_FOUND`): ID surat, penduduk, atau surat keterangan tidak ditemukan.
* `409 Conflict` (`ERR_DUPLICATE_NIK` / `ERR_DUPLICATE_LETTER_NO`): Pelanggaran keunikan NIK (`FR-PDD-07`) atau nomor surat (`FR-PDD-08`).
* `422 Unprocessable Entity` (`ERR_VALIDATION_FAILED`): Nilai tidak lolos validasi skema (misal NIK bukan 16 digit atau kategori di luar 4 kelas `BR-01`).
* `500 Internal Server Error` (`ERR_SERVER_FAILURE`): Gangguan koneksi database atau penyimpanan berkas.

---

## 3. Daftar Resource & Endpoint API (Matriks Keterlacakan)

*(Tabel ini sekaligus menjadi acuan pengisian Lembar Kerja Praktikum Bagian E.1)*

| No | Resource (Noun Jamak) | HTTP Method | Path / Endpoint | FR / User Story Terkait |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `auth` (Sessions) | `POST` | `/api/v1/auth/login` | `FR-AUTH-01`, `FR-AUTH-02` / `US-AUTH-01`, `US-AUTH-02` |
| 2 | `users` | `GET` | `/api/v1/users` | `FR-AUTH-03`, `FR-AUTH-04` / `US-AUTH-03`, `US-AUTH-04` |
| 3 | `users` | `POST` | `/api/v1/users` | `FR-AUTH-04` / `US-AUTH-04` |
| 4 | `incoming-mails` | `GET` | `/api/v1/incoming-mails` | `FR-SRT-03`, `FR-SRT-04`, `FR-SRT-05` / `US-SRT-03`, `US-SRT-04` |
| 5 | `incoming-mails` ★ | `POST` | `/api/v1/incoming-mails` | `FR-SRT-01`, `FR-SRT-02`, `FR-AI-01..09` / `US-SRT-01`, `US-SRT-02`, `US-AI-01..07` |
| 6 | `incoming-mails` | `GET` | `/api/v1/incoming-mails/{mail_id}` | `FR-SRT-03` / `US-SRT-03` |
| 7 | `incoming-mails` | `PATCH` | `/api/v1/incoming-mails/{mail_id}/verify` | `FR-VER-01` s.d. `FR-VER-04` / `US-VER-01` s.d. `US-VER-03` |
| 8 | `predictions` ★ | `POST` | `/api/v1/predictions/classify` | `FR-AI-01` s.d. `FR-AI-10` / `US-AI-01` s.d. `US-AI-08` |
| 9 | `citizens` | `GET` | `/api/v1/citizens` | `FR-PDD-02` / `US-PDD-02` |
| 10 | `citizens` | `POST` | `/api/v1/citizens` | `FR-PDD-01`, `FR-PDD-07` / `US-PDD-01`, `US-PDD-05` |
| 11 | `citizens` | `PUT` | `/api/v1/citizens/{citizen_id}` | `FR-PDD-03` / `US-PDD-03` |
| 12 | `citizen-mutations` | `POST` | `/api/v1/citizen-mutations` | `FR-PDD-04`, `FR-PDD-05`, `FR-PDD-06` / `US-PDD-04` |
| 13 | `certificates` | `POST` | `/api/v1/certificates` | `FR-SKL-01`, `FR-SKM-01`, `FR-SKP-01`, `FR-SKD-01`, `FR-PDD-08` / `US-SKL-01`, `US-SKM-01`, `US-SKP-01`, `US-SKD-01`, `US-PDD-06` |
| 14 | `certificates` | `GET` | `/api/v1/certificates/{certificate_id}/print` | `FR-SRT-07` / `US-SRT-05` |

> **Keterangan Endpoint AI (★):**
> * `POST /api/v1/incoming-mails` (memicu auto-classification saat pendaftaran surat baru).
> * `POST /api/v1/predictions/classify` (endpoint khusus inferensi klasifikasi teks surat ke 4 kategori: `Instansi`, `Lembaga`, `Masyarakat`, `Pribadi` menggunakan TF-IDF + Cosine Similarity + K-NN $K=14$, lengkap dengan penanganan *fallback* apabila latensi $> 5$ detik atau teks tidak valid).
