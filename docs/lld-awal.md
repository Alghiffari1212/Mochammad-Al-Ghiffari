# LOW-LEVEL DESIGN (LLD) AWAL

## Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI

**Versi Dokumen:** 1.0 (Draft Implementasi Fitur Prioritas *Must Have*)  
**Stack & Pola Arsitektur:** PHP 8.x (Modular Layered / Service-Repository Pattern), MySQL 8.0, Vanilla JavaScript (REST-like JSON API)  
**Acuan:** `srs.md` (P2), `user-stories.md` (P3), `hld.md` (P4)

---

## 1. Desain Modul & Class (Fitur Prioritas *Must Have*)

Sesuai aturan praktikum, desain difokuskan pada 3 modul utama berprioritas **Must Have**, termasuk modul inti **AI Auto-Classification**. Nama *class*, atribut, dan *method* ditulis dalam Bahasa Inggris dengan penjelasan dalam Bahasa Indonesia.

### 1.1 Modul 1: AI Auto-Classification Pipeline (`App\Services\AI`)

Modul ini bertanggung jawab menjalankan seluruh tahapan klasifikasi surat masuk dari teks mentah hingga menghasilkan rekomendasi salah satu dari empat kategori (`Instansi`, `Lembaga`, `Masyarakat`, `Pribadi`) dengan parameter $K=14$ (`FR-AI-01` s.d. `FR-AI-10`).

#### A. Class `TextPreprocessor`
* **Tanggung Jawab:** Melakukan pembersihan teks, tokenisasi, penghapusan stopword Bahasa Indonesia, dan stemming menggunakan algoritma Nazief & Adriani (`FR-AI-02`, `FR-AI-03`, `FR-AI-04`).
* **Atribut Kunci:**
  * `private array $stopwords`: Daftar kata umum (stopword) Bahasa Indonesia yang dimuat dari kamus lokal.
  * `private StemmerInterface $stemmer`: Instance algoritma stemming Nazief & Adriani.
* **Method Utama:**
  * `public function preprocess(string $rawText): array` — Menjalankan seluruh alur preprocessing dan mengembalikan array kata dasar (*stemmed tokens*).
  * `public function tokenize(string $cleanText): array` — Melakukan case folding, menghapus tanda baca/angka, dan memecah string menjadi array token (`FR-AI-02`).
  * `public function removeStopwords(array $tokens): array` — Menyaring token yang terdaftar dalam `$stopwords` (`FR-AI-03`).
  * `public function stemTokens(array $filteredTokens): array` — Mengubah setiap token menjadi bentuk kata dasar menggunakan Nazief & Adriani (`FR-AI-04`).

#### B. Class `TfIdfVectorizer`
* **Tanggung Jawab:** Menghitung bobot Term Frequency–Inverse Document Frequency (TF-IDF) untuk dokumen input dan membandingkannya dengan vektor dataset latih menggunakan Cosine Similarity (`FR-AI-05`, `FR-AI-06`).
* **Atribut Kunci:**
  * `private array $vocabulary`: Daftar term unik dari seluruh dokumen pada dataset latih.
  * `private array $idfScores`: Nilai Inverse Document Frequency per term.
* **Method Utama:**
  * `public function fitTransformCorpus(array $trainingDocs): array` — Membangun kosakata, menghitung IDF, dan menghasilkan matriks vektor TF-IDF untuk data latih.
  * `public function transformDocument(array $tokens): array` — Menghitung vektor bobot TF-IDF untuk satu dokumen surat masuk baru (`FR-AI-05`).
  * `public function calculateCosineSimilarity(array $vecA, array $vecB): float` — Menghitung nilai kemiripan kosinus ($0.0$ hingga $1.0$) antara vektor surat baru dengan satu vektor dokumen latih (`FR-AI-06`).

#### C. Class `KnnClassifierService`
* **Tanggung Jawab:** Mengorkestrasi pipeline AI, memuat dataset latih terlabel, menentukan 14 tetangga terdekat ($K=14$), menangani timeout/fallback, serta mencatat latensi pemrosesan (`FR-AI-07` s.d. `FR-AI-10`, `NFR-PE-01`).
* **Atribut Kunci:**
  * `private int $k = 14`: Konstanta jumlah tetangga terdekat sesuai `BR-05`.
  * `private float $timeoutSeconds = 5.0`: Batas maksimum waktu eksekusi sesuai `NFR-PE-01`.
  * `private TextPreprocessor $preprocessor`
  * `private TfIdfVectorizer $vectorizer`
  * `private TrainingDatasetRepository $datasetRepo`
* **Method Utama:**
  * `public function classify(string $rawText): array` — Menjalankan klasifikasi end-to-end dan mengembalikan struktur hasil (`predicted_category`, `confidence_score`, `is_fallback`, `fallback_reason`, `latency_ms`).
  * `private function voteMajorityCategory(array $topNeighbors): array` — Menghitung frekuensi kategori dari $K=14$ dokumen dengan skor similarity tertinggi dan menentukan kategori pemenang beserta skor keyakinannya.

---

### 1.2 Modul 2: Pengelolaan Surat Masuk & Verifikasi Manual (`App\Services\Archive`)

Modul ini menangani pencatatan surat masuk, penyimpanan berkas fisik, pencarian arsip, dan verifikasi/koreksi hasil klasifikasi AI oleh petugas (`FR-SRT-01` s.d. `FR-SRT-05`, `FR-VER-01` s.d. `FR-VER-04`).

#### Class `SuratMasukService`
* **Tanggung Jawab:** Mengelola siklus hidup arsip surat masuk mulai dari input, pemanggilan layanan AI, pencarian arsip, hingga penyimpanan hasil verifikasi/koreksi petugas.
* **Atribut Kunci:**
  * `private SuratMasukRepository $suratRepo`
  * `private KnnClassifierService $aiService`
  * `private string $uploadDir`
* **Method Utama:**
  * `public function createIncomingMail(array $data, ?array $uploadedFile, int $userId): array` — Memvalidasi keunikan nomor surat (`FR-PDD-08`), menyimpan file upload (`FR-SRT-02`), memanggil `$aiService->classify()` jika teks tersedia, dan menyimpan record awal ke database (`FR-SRT-01`).
  * `public function verifyClassification(int $suratId, string $finalCategory, int $verifierId): array` — Menyimpan kategori akhir hasil tinjauan/koreksi petugas dan memperbarui status verifikasi menjadi `VERIFIED` atau `CORRECTED` (`FR-VER-02`, `FR-VER-03`, `FR-VER-04`).
  * `public function searchArchive(string $keyword, ?string $categoryFilter = null): array` — Mencari arsip berdasarkan nomor surat, pengirim, perihal, atau isi teks (`FR-SRT-04`, `FR-SRT-05`).

---

### 1.3 Modul 3: Pengelolaan Kependudukan & Surat Keterangan (`App\Services\Civil`)

Modul ini menangani administrasi data penduduk, pencatatan mutasi (kelahiran, kematian, perpindahan), dan pembuatan 4 jenis surat keterangan siap cetak (`FR-PDD-01` s.d. `FR-PDD-08`, `FR-SKL-01`, `FR-SKM-01`, `FR-SKP-01`, `FR-SKD-01`, `FR-SRT-07`).

#### Class `CivilAdministrationService`
* **Tanggung Jawab:** Memvalidasi NIK, mengelola data penduduk dan mutasi kependudukan, serta menerbitkan draf surat keterangan (SKL, SKM, SKP, SKD).
* **Atribut Kunci:**
  * `private PendudukRepository $pendudukRepo`
  * `private SuratKeteranganRepository $suketRepo`
* **Method Utama:**
  * `public function registerCitizen(array $citizenData): array` — Memeriksa keunikan 16 digit NIK (`FR-PDD-07`) dan menyimpan data penduduk baru (`FR-PDD-01`).
  * `public function recordMutation(string $mutationType, array $mutationData, int $staffId): array` — Mencatat peristiwa `KELAHIRAN`, `KEMATIAN`, atau `PERPINDAHAN` dan memperbarui status penduduk terkait (`FR-PDD-04`, `FR-PDD-05`, `FR-PDD-06`).
  * `public function generateCertificate(string $type, string $nik, array $extraFields, int $staffId): array` — Memvalidasi data penduduk berdasarkan NIK, memvalidasi nomor surat unik (`FR-PDD-08`), membentuk konten surat sesuai jenis (`SKL`, `SKM`, `SKP`, `SKD`), dan menyimpannya agar siap dicetak (`FR-SRT-07`).

---

## 2. Skema Data (Database MySQL)

### 2.1 Diagram Relasi Entitas (ERD Teks)

* `users (1) ──< (N) surat_masuk` (Petugas mencatat & memverifikasi surat masuk)
* `users (1) ──< (N) mutasi_penduduk` (Perangkat desa mencatat peristiwa mutasi)
* `users (1) ──< (N) surat_keterangan` (Perangkat desa menerbitkan surat keterangan)
* `penduduk (1) ──< (N) mutasi_penduduk` (Satu penduduk dapat memiliki riwayat peristiwa kependudukan)
* `penduduk (1) ──< (N) surat_keterangan` (Satu penduduk dapat mengajukan berbagai jenis surat keterangan)
* `dataset_latih` (Tabel referensi mandiri berisi 50–100+ korpus teks surat terlabel untuk inferensi K-NN $K=14$)
* `system_logs` (Tabel pencatatan waktu respons & evaluasi performa prototype sesuai `NFR-PE-02`)

### 2.2 Spesifikasi Tabel & Constraint (SQL DDL)

```sql
CREATE TABLE users (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('administrator', 'petugas_sekretariat', 'perangkat_desa', 'pimpinan') NOT NULL,
    is_active TINYINT(1) NOT NULL DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE dataset_latih (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    kode_dokumen VARCHAR(50) NOT NULL UNIQUE,
    teks_mentah TEXT NOT NULL,
    teks_preprocessed TEXT NOT NULL,
    kategori ENUM('Instansi', 'Lembaga', 'Masyarakat', 'Pribadi') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_kategori (kategori)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE surat_masuk (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    nomor_surat VARCHAR(100) NOT NULL UNIQUE,
    tanggal_surat DATE NOT NULL,
    tanggal_diterima DATE NOT NULL,
    pengirim VARCHAR(150) NOT NULL,
    perihal VARCHAR(255) NOT NULL,
    teks_surat LONGTEXT NULL,
    file_path VARCHAR(255) NULL,
    kategori_ai ENUM('Instansi', 'Lembaga', 'Masyarakat', 'Pribadi') NULL,
    skor_confidence DECIMAL(5,4) NULL,
    kategori_final ENUM('Instansi', 'Lembaga', 'Masyarakat', 'Pribadi') NULL,
    status_verifikasi ENUM('PENDING', 'VERIFIED', 'CORRECTED', 'MANUAL_FALLBACK') NOT NULL DEFAULT 'PENDING',
    created_by INT UNSIGNED NOT NULL,
    verified_by INT UNSIGNED NULL,
    verified_at TIMESTAMP NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT fk_surat_creator FOREIGN KEY (created_by) REFERENCES users(id),
    CONSTRAINT fk_surat_verifier FOREIGN KEY (verified_by) REFERENCES users(id),
    INDEX idx_nomor_surat (nomor_surat),
    INDEX idx_kategori_final (kategori_final)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE penduduk (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    nik CHAR(16) NOT NULL UNIQUE,
    no_kk CHAR(16) NOT NULL,
    nama_lengkap VARCHAR(150) NOT NULL,
    tempat_lahir VARCHAR(100) NOT NULL,
    tanggal_lahir DATE NOT NULL,
    jenis_kelamin ENUM('L', 'P') NOT NULL,
    alamat TEXT NOT NULL,
    rt VARCHAR(5) NOT NULL,
    rw VARCHAR(5) NOT NULL,
    agama VARCHAR(30) NOT NULL,
    status_perkawinan VARCHAR(30) NOT NULL,
    pekerjaan VARCHAR(100) NOT NULL,
    status_kependudukan ENUM('AKTIF', 'MENINGGAL', 'PINDAH') NOT NULL DEFAULT 'AKTIF',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_nama_penduduk (nama_lengkap)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE mutasi_penduduk (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    penduduk_id INT UNSIGNED NOT NULL,
    jenis_mutasi ENUM('KELAHIRAN', 'KEMATIAN', 'PERPINDAHAN') NOT NULL,
    tanggal_peristiwa DATE NOT NULL,
    keterangan TEXT NOT NULL,
    alamat_tujuan TEXT NULL,
    recorded_by INT UNSIGNED NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_mutasi_penduduk FOREIGN KEY (penduduk_id) REFERENCES penduduk(id),
    CONSTRAINT fk_mutasi_user FOREIGN KEY (recorded_by) REFERENCES users(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE surat_keterangan (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    nomor_surat VARCHAR(100) NOT NULL UNIQUE,
    jenis_surat ENUM('SKL', 'SKM', 'SKP', 'SKD') NOT NULL,
    penduduk_id INT UNSIGNED NOT NULL,
    tanggal_terbit DATE NOT NULL,
    keperluan VARCHAR(255) NOT NULL,
    data_tambahan JSON NULL,
    created_by INT UNSIGNED NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_suket_penduduk FOREIGN KEY (penduduk_id) REFERENCES penduduk(id),
    CONSTRAINT fk_suket_user FOREIGN KEY (created_by) REFERENCES users(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE system_logs (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    module_name VARCHAR(50) NOT NULL,
    action_name VARCHAR(50) NOT NULL,
    latency_ms INT UNSIGNED NOT NULL,
    status_code VARCHAR(30) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

---

## 3. Spesifikasi API Detail (Endpoint Inti)

Seluruh endpoint selain `/api/auth/login` wajib menyertakan sesi terautentikasi (`NFR-SEC-01`) dan diperiksa berdasarkan role (`NFR-SEC-02`).

### 3.1 Autentikasi Pengguna (`FR-AUTH-01`, `FR-AUTH-02`)
* **Method & Path:** `POST /api/auth/login`
* **Request Body (JSON):**
  ```json
  {
    "username": "petugas.tu",
    "password": "PasswordRahasia123"
  }
  ```
* **Response Sukses (`200 OK`):**
  ```json
  {
    "status": "success",
    "message": "Login berhasil",
    "data": {
      "user_id": 2,
      "name": "Siti Aminah",
      "role": "petugas_sekretariat"
    }
  }
  ```

### 3.2 Input Surat Masuk & Auto-Classification AI (`FR-SRT-01..02`, `FR-AI-01..10`)
* **Method & Path:** `POST /api/surat-masuk`
* **Request Body (`multipart/form-data`):**
  * `nomor_surat`: `"005/124/415.32/2026"`
  * `tanggal_surat`: `"2026-12-10"`
  * `tanggal_diterima`: `"2026-12-14"`
  * `pengirim`: `"Dinas Pemberdayaan Masyarakat dan Desa"`
  * `perihal`: `"Undangan Rapat Koordinasi Administrasi Desa"`
  * `teks_surat`: `"Dengan hormat, mengharap kehadiran Kepala Desa pada rapat koordinasi tata kelola administrasi pemerintahan desa..."`
  * `file_dokumen`: *(Binary PDF/JPG/PNG, opsional jika teks sudah diisi)*
* **Response Sukses (`201 Created`):**
  ```json
  {
    "status": "success",
    "message": "Surat masuk berhasil dicatat dan diklasifikasikan",
    "data": {
      "surat_id": 15,
      "nomor_surat": "005/124/415.32/2026",
      "ai_classification": {
        "predicted_category": "Instansi",
        "confidence_score": 0.8571,
        "k_parameter": 14,
        "status_verifikasi": "PENDING",
        "is_fallback": false,
        "latency_ms": 420
      }
    }
  }
  ```

### 3.3 Verifikasi / Koreksi Manual Kategori (`FR-VER-01..04`)
* **Method & Path:** `PATCH /api/surat-masuk/{id}/verify`
* **Request Body (JSON):**
  ```json
  {
    "kategori_final": "Lembaga",
    "is_corrected": true
  }
  ```
* **Response Sukses (`200 OK`):**
  ```json
  {
    "status": "success",
    "message": "Kategori akhir surat berhasil disimpan",
    "data": {
      "surat_id": 15,
      "kategori_ai": "Instansi",
      "kategori_final": "Lembaga",
      "status_verifikasi": "CORRECTED",
      "verified_at": "2026-12-14T22:15:00+07:00"
    }
  }
  ```

### 3.4 Registrasi Data Penduduk (`FR-PDD-01`, `FR-PDD-07`)
* **Method & Path:** `POST /api/penduduk`
* **Request Body (JSON):**
  ```json
  {
    "nik": "3517091205980001",
    "no_kk": "3517090101100004",
    "nama_lengkap": "Budi Santoso",
    "tempat_lahir": "Jombang",
    "tanggal_lahir": "1998-05-12",
    "jenis_kelamin": "L",
    "alamat": "Dusun Pundong RT 02 RW 01",
    "rt": "02",
    "rw": "01",
    "agama": "Islam",
    "status_perkawinan": "Belum Kawin",
    "pekerjaan": "Wiraswasta"
  }
  ```
* **Response Sukses (`201 Created`):**
  ```json
  {
    "status": "success",
    "message": "Data penduduk berhasil disimpan",
    "data": {
      "penduduk_id": 42,
      "nik": "3517091205980001",
      "nama_lengkap": "Budi Santoso"
    }
  }
  ```

### 3.5 Pembuatan Surat Keterangan (`FR-SKL-01`, `FR-SKM-01`, `FR-SKP-01`, `FR-SKD-01`, `FR-PDD-08`)
* **Method & Path:** `POST /api/surat-keterangan`
* **Request Body (JSON):**
  ```json
  {
    "nomor_surat": "470/088/415.32.10/2026",
    "jenis_surat": "SKD",
    "nik": "3517091205980001",
    "tanggal_terbit": "2026-12-14",
    "keperluan": "Persyaratan Administrasi Perbankan"
  }
  ```
* **Response Sukses (`201 Created`):**
  ```json
  {
    "status": "success",
    "message": "Surat Keterangan Domisili berhasil dibuat",
    "data": {
      "suket_id": 9,
      "nomor_surat": "470/088/415.32.10/2026",
      "jenis_surat": "SKD",
      "print_url": "/surat-keterangan/9/print"
    }
  }
  ```

### 3.6 Daftar Kode Error API

| HTTP Status | Kode Error Aplikasi | Kondisi Penyebab | Pesan Ramah Pengguna |
| :--- | :--- | :--- | :--- |
| `400 Bad Request` | `ERR_INVALID_INPUT` | Field wajib kosong atau format tanggal/NIK tidak 16 digit. | "Data yang dimasukkan belum lengkap atau format tidak sesuai. Silakan periksa kembali." |
| `401 Unauthorized` | `ERR_AUTH_FAILED` | Username/password salah atau sesi login telah habis (`FR-AUTH-02`). | "Username atau kata sandi tidak valid. Silakan coba lagi." |
| `403 Forbidden` | `ERR_ROLE_DENIED` | Pengguna mengakses endpoint di luar hak akses role miliknya (`FR-AUTH-03`). | "Anda tidak memiliki hak akses untuk melakukan tindakan ini." |
| `404 Not Found` | `ERR_RESOURCE_NOT_FOUND` | ID surat masuk atau NIK penduduk tidak ditemukan di database. | "Data yang dicari tidak ditemukan dalam sistem." |
| `409 Conflict` | `ERR_DUPLICATE_NIK` | NIK sudah terdaftar pada tabel `penduduk` (`FR-PDD-07`). | "NIK sudah terdaftar dalam sistem. Gunakan menu pencarian untuk memperbarui data." |
| `409 Conflict` | `ERR_DUPLICATE_LETTER_NO` | Nomor surat sudah digunakan sebelumnya (`FR-PDD-08`). | "Nomor surat sudah terdaftar. Silakan gunakan nomor surat yang berbeda." |
| `422 Unprocessable Entity` | `ERR_AI_EMPTY_TEXT` | Teks surat kosong setelah preprocessing; memicu fallback manual. | "Teks surat terlalu singkat atau kosong untuk dianalisis AI. Silakan pilih kategori secara manual." |
| `500 Internal Server Error` | `ERR_SERVER_FAILURE` | Kegagalan koneksi database MySQL atau error penyimpanan file. | "Terjadi gangguan pada server. Data tidak tersimpan, silakan ulangi beberapa saat lagi." |

---

## 4. Sequence Diagram & Alur Detail Fitur AI (termasuk Timeout & Kegagalan)

```mermaid
sequenceDiagram
    actor Petugas as Petugas Kesekretariatan
    participant UI as Web UI (JS)
    participant Ctrl as SuratMasukController
    participant AI as KnnClassifierService
    participant Pre as TextPreprocessor
    participant Vec as TfIdfVectorizer
    participant DB as MySQL Database

    Petugas->>UI: Input metadata & teks/file surat, klik "Simpan & Klasifikasi"
    UI->>UI: Validasi field wajib di sisi client
    UI->>Ctrl: POST /api/surat-masuk (multipart/form-data)
    Ctrl->>DB: Cek keunikan nomor_surat (FR-PDD-08)
    
    alt Nomor Surat Duplikat
        DB-->>Ctrl: Exists
        Ctrl-->>UI: 409 ERR_DUPLICATE_LETTER_NO
        UI-->>Petugas: Tampilkan peringatan nomor surat duplikat
    else Nomor Surat Unik
        Ctrl->>AI: classify(rawText) [Start Timer]
        
        alt Teks Kosong / Tidak Terbaca
            AI-->>Ctrl: Result(is_fallback=true, reason="EMPTY_TEXT")
        else Teks Valid
            AI->>Pre: preprocess(rawText)
            Pre-->>AI: stemmedTokens[]
            AI->>DB: SELECT id, teks_preprocessed, kategori FROM dataset_latih
            DB-->>AI: trainingRows[]
            
            alt Jumlah Dataset Latih < 14 atau Gagal Query
                AI-->>Ctrl: Result(is_fallback=true, reason="INSUFFICIENT_TRAINING_DATA")
            else Dataset Latih Memadai (>= 14)
                AI->>Vec: transformDocument(stemmedTokens) & calculateCosineSimilarity()
                Vec-->>AI: similarityList[]
                AI->>AI: Check Elapsed Time <= 5000ms (NFR-PE-01)
                
                alt Waktu > 5000ms (Timeout) atau Max Similarity == 0
                    AI-->>Ctrl: Result(is_fallback=true, reason="TIMEOUT_OR_ZERO_SIMILARITY")
                else Klasifikasi Sukses
                    AI->>AI: Ambil Top K=14 & Majority Voting
                    AI-->>Ctrl: Result(category="Instansi", confidence=0.8571, is_fallback=false)
                end
            end
        end

        Ctrl->>DB: INSERT INTO surat_masuk & system_logs
        DB-->>Ctrl: surat_id
        Ctrl-->>UI: 201 Created (Data Surat + Rekomendasi AI / Status Fallback)
        UI-->>Petugas: Tampilkan rekomendasi kategori AI + tombol Setujui / Koreksi
    end
```

---

## 5. Rancangan Error Handling & Mekanisme Fallback

Untuk menjaga keandalan sistem (`NFR-REL-01`) dan kenyamanan pengguna (`NFR-USE-01`), kegagalan pada komponen AI **tidak boleh menggagalkan penyimpanan arsip surat masuk**:

| Skenario Kegagalan | Deteksi Sistem | Mekanisme Pemulihan / Fallback | Pesan Ramah Pengguna |
| :--- | :--- | :--- | :--- |
| **Input Teks Kosong / File Scan Gambar Non-Teks** | Panjang string hasil ekstraksi = `0` atau jumlah token bersih setelah stopword removal = `0`. | Sistem tetap menyimpan data surat & file fisik dengan `status_verifikasi = 'MANUAL_FALLBACK'`, lalu langsung membuka dropdown pilihan kategori manual (`Instansi`, `Lembaga`, `Masyarakat`, `Pribadi`). | *"Teks surat tidak terbaca atau kosong. Arsip tetap tersimpan—silakan pilih kategori surat secara manual."* |
| **Dataset Latih Belum Siap ($< 14$ Dokumen)** | `COUNT(*)` pada tabel `dataset_latih` kurang dari nilai parameter $K=14$. | Modul AI melewati proses K-NN tanpa melempar *fatal error*, mencatat log peringatan admin, dan mengalihkan petugas ke pemilihan kategori manual. | *"Data latih AI belum mencukupi (minimal 14 data). Silakan tentukan kategori surat secara manual."* |
| **Timeout Eksekusi AI ($> 5$ Detik)** | Pemeriksaan selisih `microtime(true)` pada setiap iterasi perhitungan Cosine Similarity melebihi batas `5.0` detik (`NFR-PE-01`). | Eksekusi loop AI dihentikan (*graceful break*), sistem mencatat latensi timeout ke `system_logs`, dan meminta petugas memilih kategori secara manual. | *"Proses analisis AI melebihi batas waktu 5 detik. Silakan pilih kategori secara manual agar pekerjaan tidak tertunda."* |
| **Skor Kemiripan Nol / Istilah Ambigu (`FAKTA-3`)** | Seluruh nilai Cosine Similarity = $0.0$ (kata pada surat baru belum ada di kosakata data latih) atau selisih suara antar-kelas sangat tipis. | Sistem menandai rekomendasi dengan badge kuning **"Perlu Verifikasi"** dan mewajibkan petugas mengonfirmasi atau mengubah kategori (`FR-VER-02`, `FR-VER-03`). | *"Kemiripan teks rendah atau mengandung istilah ambigu. Mohon periksa dan pastikan kategori yang dipilih sudah sesuai."* |
| **Kegagalan Koneksi / Upload Sementara** | Error jaringan pada JavaScript `fetch()` saat mengirim form. | Tombol submit diaktifkan kembali tanpa menghapus isian form di layar sehingga petugas dapat menekan tombol **Coba Lagi (Retry)** tanpa mengetik ulang. | *"Koneksi ke server terputus. Data pada formulir masih tersimpan, silakan klik Simpan kembali."* |

---

## 6. Keputusan Teknis yang Perlu Ditetapkan Tim

Sebelum memulai fase pengkodean (Pertemuan 05–07), tim perlu menetapkan 3 pilihan library teknis PHP berikut:

1. **Library Stemming Nazief & Adriani (`FR-AI-04`):**
   * *Opsi A:* Menggunakan paket Composer **`sastrawi/sastrawi`** (implementasi standar algoritma Nazief & Adriani untuk Bahasa Indonesia, stabil dan siap pakai).
   * *Opsi B:* Menulis *class* PHP custom algoritma Nazief & Adriani beserta kamus kata dasar SQL/TXT sendiri (lebih ringan tanpa dependensi eksternal, namun butuh waktu pengujian aturan imbuhan).
   * *Kriteria Pilih:* Ketersediaan Composer di server lokal dan waktu pengembangan 1 semester.
   * `[KEPUTUSAN TIM: Pilih Opsi A (sastrawi/sastrawi) atau Opsi B (Custom PHP Nazief-Adriani)]`

2. **Ekstraksi Teks Dokumen PDF (`FR-AI-01`):**
   * *Opsi A:* Menggunakan **`smalot/pdfparser`** untuk mengekstrak teks otomatis dari file PDF berbasis teks, ditambah input textarea fallback untuk file hasil scan gambar.
   * *Opsi B:* Mewajibkan petugas menyalin/mengisi ringkasan teks surat pada kolom textarea saat mengunggah file PDF/gambar (tanpa parser otomatis).
   * *Kriteria Pilih:* Kemudahan penggunaan oleh petugas tata usaha (`NFR-USE-01`) vs kompleksitas parsing format PDF beragam.
   * `[KEPUTUSAN TIM: Pilih Opsi A (smalot/pdfparser + fallback textarea) atau Opsi B (Input textarea langsung)]`

3. **Pencetakan Surat Keterangan (`FR-SRT-07`):**
   * *Opsi A:* Template HTML/CSS khusus cetak (`@media print`) yang langsung memanggil dialog cetak browser (`window.print()`).
   * *Opsi B:* Menggunakan library **`dompdf/dompdf`** untuk menghasilkan file PDF terunduh sebelum dicetak.
   * *Kriteria Pilih:* Konsistensi margin/kop surat resmi desa lintas browser.
   * `[KEPUTUSAN TIM: Pilih Opsi A (HTML Print CSS) atau Opsi B (dompdf/dompdf)]`

---

## 7. Matriks Traceability (Elemen Desain LLD $\leftrightarrow$ SRS FR/NFR)

| Komponen / Elemen Desain LLD | ID FR Terkait | ID NFR Terkait | Keterangan Keterlacakan |
| :--- | :--- | :--- | :--- |
| Tabel `users` & Auth/RBAC Middleware (`HLD §5`) | `FR-AUTH-01` s.d. `FR-AUTH-04` | `NFR-SEC-01`, `NFR-SEC-02` | Validasi login, penolakan akses tidak sah, dan pembatasan hak akses per role. |
| `SuratMasukService::createIncomingMail()` & `POST /api/surat-masuk` | `FR-SRT-01`, `FR-SRT-02`, `FR-PDD-08` | `NFR-PE-02`, `NFR-REL-01` | Pencatatan metadata surat masuk, validasi nomor surat unik, dan penyimpanan berkas digital. |
| `SuratMasukService::searchArchive()` | `FR-SRT-03`, `FR-SRT-04`, `FR-SRT-05` | `NFR-PE-02`, `NFR-USE-01` | Penampilan daftar/detail arsip dan pencarian arsip berdasarkan kriteria. |
| `TextPreprocessor` (`tokenize`, `removeStopwords`, `stemTokens`) | `FR-AI-01`, `FR-AI-02`, `FR-AI-03`, `FR-AI-04` | `NFR-MAI-01` | Pemrosesan teks awal (tokenisasi, stopword removal, stemming Nazief & Adriani) secara modular. |
| `TfIdfVectorizer` (`transformDocument`, `calculateCosineSimilarity`) | `FR-AI-05`, `FR-AI-06` | `NFR-FS-01`, `NFR-PE-01` | Pembobotan kata TF-IDF dan pengukuran kemiripan vektor Cosine Similarity. |
| `KnnClassifierService::classify()` & Tabel `dataset_latih` | `FR-AI-07`, `FR-AI-08`, `FR-AI-09`, `FR-AI-10` | `NFR-FS-01`, `NFR-PE-01` | Klasifikasi K-NN ($K=14$) berbasis data terlabel menjadi 4 kategori dalam waktu $\le 5$ detik. |
| `SuratMasukService::verifyClassification()` & `PATCH /api/surat-masuk/{id}/verify` | `FR-VER-01`, `FR-VER-02`, `FR-VER-03`, `FR-VER-04` | `NFR-FS-01`, `NFR-USE-01` | Peninjauan, koreksi manual jika hasil AI keliru/ambigu, dan penyimpanan kategori final. |
| `CivilAdministrationService::registerCitizen()` & `recordMutation()` | `FR-PDD-01` s.d. `FR-PDD-07` | `NFR-SEC-03`, `NFR-REL-01` | Pengelolaan data penduduk, validasi NIK unik, serta pencatatan kelahiran, kematian, dan perpindahan. |
| `CivilAdministrationService::generateCertificate()` & `POST /api/surat-keterangan` | `FR-SKL-01`, `FR-SKM-01`, `FR-SKP-01`, `FR-SKD-01`, `FR-SRT-07`, `FR-PDD-08` | `NFR-USE-01`, `NFR-SEC-03` | Pembuatan dan pencetakan 4 jenis surat keterangan berbasis data penduduk terverifikasi. |
| Tabel `system_logs` & Mekanisme Fallback (`LLD §4–5`) | Seluruh `FR-AI-*` & `FR-SRT-*` | `NFR-PE-01`, `NFR-PE-02`, `NFR-REL-01` | Pencatatan metrik waktu respons prototype dan jaminan kelangsungan proses saat AI gagal/timeout. |
