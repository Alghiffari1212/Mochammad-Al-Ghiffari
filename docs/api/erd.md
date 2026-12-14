# ENTITY RELATIONSHIP DIAGRAM (ERD) & PEMODELAN DATA

## Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI

**Acuan Dokumen:** `srs.md` (PTM-02), `user-stories.md` (PTM-03), `lld-awal.md` (PTM-04), `openapi.yaml` (PTM-05)  
**Target RDBMS:** MySQL 8.0 / MariaDB (InnoDB, `utf8mb4`)

---

## 1. Diagram ERD (Mermaid)

Diagram berikut memodelkan 7 entitas utama sistem beserta *Primary Key* (`PK`), *Foreign Key* (`FK`), *Unique Key* (`UK`), dan kardinalitas relasi antar-tabel:

```mermaid
erDiagram
    USERS {
        int id PK "AUTO_INCREMENT"
        varchar(100) name "NOT NULL"
        varchar(50) username UK "NOT NULL, UNIQUE"
        varchar(255) password_hash "NOT NULL (Bcrypt/Argon2)"
        enum role "NOT NULL (administrator, petugas_sekretariat, perangkat_desa, pimpinan)"
        tinyint(1) is_active "NOT NULL, DEFAULT 1"
        datetime created_at "NOT NULL, DEFAULT CURRENT_TIMESTAMP"
        datetime updated_at "NOT NULL"
    }

    DATASET_LATIH {
        int id PK "AUTO_INCREMENT"
        varchar(50) kode_dokumen UK "NOT NULL, UNIQUE"
        text teks_mentah "NOT NULL"
        text teks_preprocessed "NOT NULL (Hasil Nazief-Adriani)"
        enum kategori "NOT NULL (Instansi, Lembaga, Masyarakat, Pribadi)"
        datetime created_at "NOT NULL, DEFAULT CURRENT_TIMESTAMP"
    }

    SURAT_MASUK {
        int id PK "AUTO_INCREMENT"
        varchar(100) nomor_surat UK "NOT NULL, UNIQUE (BR-10)"
        date tanggal_surat "NOT NULL"
        date tanggal_diterima "NOT NULL"
        varchar(150) pengirim "NOT NULL"
        varchar(255) perihal "NOT NULL"
        longtext teks_surat "NULL"
        varchar(255) file_path "NULL"
        enum kategori_ai "NULL (Instansi, Lembaga, Masyarakat, Pribadi)"
        decimal(5_4) skor_confidence "NULL (0.0000 - 1.0000)"
        enum kategori_final "NULL (Instansi, Lembaga, Masyarakat, Pribadi)"
        enum status_verifikasi "NOT NULL (PENDING, VERIFIED, CORRECTED, MANUAL_FALLBACK)"
        int created_by FK "NOT NULL -> USERS.id"
        int verified_by FK "NULL -> USERS.id"
        datetime verified_at "NULL"
        datetime created_at "NOT NULL"
        datetime updated_at "NOT NULL"
    }

    PENDUDUK {
        int id PK "AUTO_INCREMENT"
        char(16) nik UK "NOT NULL, UNIQUE (BR-09)"
        char(16) no_kk "NOT NULL"
        varchar(150) nama_lengkap "NOT NULL"
        varchar(100) tempat_lahir "NOT NULL"
        date tanggal_lahir "NOT NULL"
        enum jenis_kelamin "NOT NULL (L, P)"
        text alamat "NOT NULL"
        varchar(5) rt "NOT NULL"
        varchar(5) rw "NOT NULL"
        varchar(30) agama "NOT NULL"
        varchar(30) status_perkawinan "NOT NULL"
        varchar(100) pekerjaan "NOT NULL"
        enum status_kependudukan "NOT NULL (AKTIF, MENINGGAL, PINDAH)"
        datetime created_at "NOT NULL"
        datetime updated_at "NOT NULL"
    }

    MUTASI_PENDUDUK {
        int id PK "AUTO_INCREMENT"
        int penduduk_id FK "NOT NULL -> PENDUDUK.id"
        enum jenis_mutasi "NOT NULL (KELAHIRAN, KEMATIAN, PERPINDAHAN)"
        date tanggal_peristiwa "NOT NULL"
        text keterangan "NOT NULL"
        text alamat_tujuan "NULL"
        int recorded_by FK "NOT NULL -> USERS.id"
        datetime created_at "NOT NULL"
    }

    SURAT_KETERANGAN {
        int id PK "AUTO_INCREMENT"
        varchar(100) nomor_surat UK "NOT NULL, UNIQUE (BR-10)"
        enum jenis_surat "NOT NULL (SKL, SKM, SKP, SKD)"
        int penduduk_id FK "NOT NULL -> PENDUDUK.id"
        date tanggal_terbit "NOT NULL"
        varchar(255) keperluan "NOT NULL"
        json data_tambahan "NULL"
        int created_by FK "NOT NULL -> USERS.id"
        datetime created_at "NOT NULL"
    }

    SYSTEM_LOGS {
        bigint id PK "AUTO_INCREMENT"
        varchar(50) module_name "NOT NULL"
        varchar(50) action_name "NOT NULL"
        int latency_ms "NOT NULL (Target AI <= 5000 ms)"
        varchar(30) status_code "NOT NULL"
        datetime created_at "NOT NULL"
    }

    USERS ||--o{ SURAT_MASUK : "mencatat (created_by)"
    USERS ||--o{ SURAT_MASUK : "memverifikasi (verified_by)"
    USERS ||--o{ MUTASI_PENDUDUK : "mencatat (recorded_by)"
    USERS ||--o{ SURAT_KETERANGAN : "menerbitkan (created_by)"
    PENDUDUK ||--o{ MUTASI_PENDUDUK : "mengalami mutasi"
    PENDUDUK ||--o{ SURAT_KETERANGAN : "mengajukan surat"
```

> **Catatan Referensi Dataset Latih (`[ASUMSI-01]`):** Entitas `DATASET_LATIH` berdiri sebagai tabel korpus referensi terlabel (50–100+ dokumen awal sesuai `ASUMSI-04` dan `FR-AI-10`) yang dibaca secara *read-only* saat proses kalkulasi TF-IDF dan Cosine Similarity pada `SURAT_MASUK`, sehingga tidak memerlukan kolom Foreign Key langsung pada tabel `SURAT_MASUK`.

---

## 2. Constraint Bisnis Penting

Seluruh aturan integritas data berikut diturunkan langsung dari *Business Rules* (`BR`) dan *Non-Functional Requirements* (`NFR`) pada `srs.md`:

| Entitas | Kolom | Jenis Constraint | Aturan Bisnis & Acuan |
| :--- | :--- | :--- | :--- |
| `USERS` | `username` | `UNIQUE`, `NOT NULL` | Mencegah duplikasi identitas akun pengguna (`FR-AUTH-04`). |
| `USERS` | `role` | `ENUM` | Hanya menerima 4 nilai valid: `administrator`, `petugas_sekretariat`, `perangkat_desa`, `pimpinan` (`BR-12`, `NFR-SEC-02`). |
| `USERS` | `password_hash` | `NOT NULL` (Hidden in API) | Disimpan dalam bentuk hash satu arah; tidak pernah dikembalikan pada skema respons API (`NFR-SEC-01`). |
| `SURAT_MASUK` | `nomor_surat` | `UNIQUE`, `NOT NULL` | Nomor surat masuk tidak boleh duplikat dalam sistem (`FR-PDD-08`, `BR-10`). |
| `SURAT_MASUK` | `kategori_ai` & `kategori_final` | `ENUM` (`NULL` allowed) | Hanya boleh berisi `Instansi`, `Lembaga`, `Masyarakat`, atau `Pribadi` (`BR-01`). |
| `SURAT_MASUK` | `skor_confidence` | `CHECK (0.0 <= skor <= 1.0)` | Rentang proporsi suara mayoritas dari $K=14$ tetangga terdekat (`BR-05`). |
| `SURAT_MASUK` | `status_verifikasi` | `ENUM`, `NOT NULL` | Melacak siklus human-in-the-loop: `PENDING` (menunggu tinjauan), `VERIFIED` (disetujui petugas), `CORRECTED` (dikoreksi petugas), `MANUAL_FALLBACK` (AI dilewati/gagal) (`BR-02`, `BR-03`). |
| `PENDUDUK` | `nik` | `CHAR(16)`, `UNIQUE`, `NOT NULL` | Nomor Induk Kependudukan wajib tepat 16 digit angka dan unik secara nasional (`FR-PDD-07`, `BR-09`). |
| `PENDUDUK` | `status_kependudukan` | `ENUM`, `DEFAULT 'AKTIF'` | Otomatis diperbarui menjadi `MENINGGAL` atau `PINDAH` saat mutasi `KEMATIAN` atau `PERPINDAHAN` dicatat (`FR-PDD-05`, `FR-PDD-06`). |
| `SURAT_KETERANGAN` | `nomor_surat` | `UNIQUE`, `NOT NULL` | Nomor surat keterangan keluar harus unik (`FR-PDD-08`, `BR-10`). |
| `SURAT_KETERANGAN` | `jenis_surat` | `ENUM`, `NOT NULL` | Dibatasi pada 4 jenis layanan: `SKL`, `SKM`, `SKP`, `SKD` (`FR-SKL-01` s.d. `FR-SKD-01`). |
| `SYSTEM_LOGS` | `latency_ms` | `INT UNSIGNED`, `NOT NULL` | Mencatat waktu respons tiap fungsi, khususnya memastikan pipeline AI $\le 5000\text{ ms}$ (`NFR-PE-01`, `NFR-PE-02`). |

---

## 3. Tabel Pemetaan Entitas Database terhadap Endpoint API

| Entitas Database | Endpoint API yang Menggunakan | Operasi CRUD | Requirement / User Story Terkait |
| :--- | :--- | :--- | :--- |
| **`USERS`** | `POST /api/v1/auth/login`<br>`GET /api/v1/users`<br>`POST /api/v1/users` | Read (Auth),<br>Read All,<br>Create | `FR-AUTH-01` s.d. `FR-AUTH-04`<br>`US-AUTH-01` s.d. `US-AUTH-04` |
| **`DATASET_LATIH`** | `POST /api/v1/incoming-mails`<br>`POST /api/v1/predictions/classify` | Read (Corpus Vectorization) | `FR-AI-05` s.d. `FR-AI-10`<br>`US-AI-03` s.d. `US-AI-08` |
| **`SURAT_MASUK`** | `GET /api/v1/incoming-mails`<br>`POST /api/v1/incoming-mails`<br>`GET /api/v1/incoming-mails/{mail_id}`<br>`PATCH /api/v1/incoming-mails/{mail_id}/verify` | Read/Search,<br>Create,<br>Read Detail,<br>Update (Verify) | `FR-SRT-01` s.d. `FR-SRT-05`, `FR-VER-01` s.d. `FR-VER-04`<br>`US-SRT-01` s.d. `US-SRT-04`, `US-VER-01` s.d. `US-VER-03` |
| **`PENDUDUK`** | `GET /api/v1/citizens`<br>`POST /api/v1/citizens`<br>`PUT /api/v1/citizens/{citizen_id}`<br>`POST /api/v1/citizen-mutations`<br>`POST /api/v1/certificates` | Read/Search,<br>Create,<br>Update,<br>Update Status,<br>Read Reference | `FR-PDD-01` s.d. `FR-PDD-07`<br>`US-PDD-01` s.d. `US-PDD-05` |
| **`MUTASI_PENDUDUK`** | `POST /api/v1/citizen-mutations` | Create | `FR-PDD-04`, `FR-PDD-05`, `FR-PDD-06`<br>`US-PDD-04` |
| **`SURAT_KETERANGAN`** | `POST /api/v1/certificates`<br>`GET /api/v1/certificates/{certificate_id}/print` | Create,<br>Read (Render Print) | `FR-SKL-01`, `FR-SKM-01`, `FR-SKP-01`, `FR-SKD-01`, `FR-SRT-07`<br>`US-SKL-01`, `US-SKM-01`, `US-SKP-01`, `US-SKD-01`, `US-SRT-05` |
| **`SYSTEM_LOGS`** | Seluruh Endpoint Inti (`POST /incoming-mails`, `POST /predictions/classify`, dll.) | Create (Audit Log) | `NFR-PE-01`, `NFR-PE-02`, `NFR-REL-01` |
