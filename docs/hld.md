# HIGH-LEVEL DESIGN (HLD)

## Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI

**Versi Dokumen:** 1.0 (Milestone 1 — Architecture Design Review)  
**Platform & Stack:** Website (HTML/CSS/JavaScript, PHP, MySQL)  
**Fitur AI Inti:** Auto-Classification Surat Masuk (Text Mining, TF-IDF, Cosine Similarity, K-NN K=14)  
**Acuan:** `prd.md` (P2), `srs.md` (P2), `user-stories.md` (P3)

---

## 1. Diagram Arsitektur Sistem

Sistem dirancang menggunakan arsitektur **Layered Client-Server (Monolithic Modular Web Architecture)** yang berjalan secara lokal/on-premise pada server web PHP dan database MySQL tanpa ketergantungan pada API AI cloud eksternal.

```mermaid
flowchart TB
    subgraph Client ["Client Layer (Web Browser)"]
        UI["Web UI (HTML5, CSS3, JavaScript)"]
        ClientVal["Client-Side Validation & Print Preview"]
    end

    subgraph AppServer ["Application Server Layer (PHP Backend)"]
        Router["Front Controller & Router"]
        AuthGuard["Auth & RBAC Middleware"]
        
        subgraph CoreModules ["Core Business Modules"]
            AuthMod["Authentication & User Management Module"]
            SuratMod["Surat Masuk & Arsip Module"]
            VerifMod["Verifikasi & Koreksi Manual Module"]
            PendudukMod["Data Kependudukan Module"]
            SuketMod["Surat Keterangan Generator Module"]
            ReportMod["Dashboard & Laporan Module (Should Have)"]
        end

        subgraph AIService ["Internal AI Classification Module (PHP)"]
            TextExtract["Text Extraction & Input Guard"]
            Preproc["Text Preprocessing (Tokenisasi, Stopword, Nazief-Adriani)"]
            Vectorizer["TF-IDF & Cosine Similarity Engine"]
            KnnEngine["K-NN Classifier (K=14)"]
            FallbackHandler["Fallback & Confidence Handler"]
        end
    end

    subgraph DataLayer ["Data & Storage Layer"]
        MySQL[("MySQL Relational Database\n(Users, Arsip, Dataset Latih, Penduduk, Surat Keterangan)")]
        FileStore["Local File Storage\n(Dokumen PDF/Scan Surat Masuk)"]
    end

    UI <-->|HTTPS / JSON & HTML| Router
    ClientVal --> UI
    Router --> AuthGuard
    AuthGuard --> AuthMod
    AuthGuard --> SuratMod
    AuthGuard --> VerifMod
    AuthGuard --> PendudukMod
    AuthGuard --> SuketMod
    AuthGuard --> ReportMod

    SuratMod -->|Kirim Teks Surat| TextExtract
    TextExtract --> Preproc
    Preproc --> Vectorizer
    Vectorizer <-->|Ambil Dataset Terlabel| MySQL
    Vectorizer --> KnnEngine
    KnnEngine -->|Rekomendasi Kategori| SuratMod
    KnnEngine -.->|Gagal / Timeout / Input Kosong| FallbackHandler
    FallbackHandler -.->|Mode Manual| SuratMod

    AuthMod <--> MySQL
    SuratMod <--> MySQL
    SuratMod <-->|Simpan/Baca File| FileStore
    VerifMod <--> MySQL
    PendudukMod <--> MySQL
    SuketMod <--> MySQL
    ReportMod <--> MySQL
```

**Catatan Batasan Eksternal:** Sesuai batasan pada `prd.md` dan `srs.md` (`BR-15`, `BR-16`), arsitektur ini **tidak terhubung ke layanan API eksternal maupun GPU cloud server**.

---

## 2. Deskripsi Komponen & Keputusan Teknologi

### 2.1 Peran dan Tanggung Jawab Komponen

| Layer | Komponen | Peran & Tanggung Jawab | Teknologi Usulan |
| :--- | :--- | :--- | :--- |
| **Client** | Web UI & Client Validator | Menyediakan antarmuka form surat masuk, tampilan rekomendasi AI, panel verifikasi petugas, pengelolaan data penduduk, pencarian arsip, dan pratinjau cetak surat keterangan. Melakukan validasi awal input sebelum dikirim ke server. | HTML5, CSS3, Vanilla JavaScript (Fetch API / AJAX) |
| **Application** | Front Controller & Auth/RBAC Guard | Menerima seluruh permintaan HTTP, memverifikasi sesi login (`NFR-SEC-01`), dan membatasi akses endpoint berdasarkan role pengguna (`NFR-SEC-02`: Petugas Kesekretariatan, Perangkat Desa, Pimpinan, Administrator). | PHP 8.x (Session & Middleware) |
| **Application** | Surat Masuk & Verifikasi Module | Menangani pencatatan metadata surat masuk, pengunggahan file dokumen, pencarian arsip, serta menyimpan keputusan verifikasi/koreksi kategori akhir oleh petugas (`FR-SRT-01..05`, `FR-VER-01..04`). | PHP 8.x |
| **Application** | Internal AI Classification Module | Menjalankan pipeline klasifikasi teks secara sinkron: ekstraksi teks, preprocessing (tokenisasi, stopword removal, stemming Nazief & Adriani), pembobotan TF-IDF, perhitungan Cosine Similarity terhadap dataset latih, dan klasifikasi K-NN (`K=14`) ke dalam 4 kelas (`FR-AI-01..10`). | PHP 8.x (Library/Modul Text Mining Lokal) |
| **Application** | Kependudukan & Surat Keterangan Module | Mengelola CRUD data penduduk, mutasi (lahir, mati, pindah), validasi keunikan NIK & nomor surat (`FR-PDD-01..08`), serta menyusun dokumen cetak SKL, SKM, SKP, dan SKD (`FR-SKL-01`, `FR-SKM-01`, `FR-SKP-01`, `FR-SKD-01`, `FR-SRT-07`). | PHP 8.x + HTML-to-PDF / Print Template |
| **Data** | MySQL Database & Local File Storage | Menyimpan data relasional terstruktur (akun, arsip surat, dataset latih AI, penduduk, surat keterangan, log evaluasi latensi) dan menyimpan berkas fisik hasil unggahan surat masuk di direktori terproteksi. | MySQL 8.0 / MariaDB & Local Filesystem |

### 2.2 Analisis Trade-Off Keputusan Arsitektur AI

Untuk memenuhi konstrain prototype 1 semester, biaya minimal, tanpa GPU (`BR-16`), serta target akurasi $\ge 80\%$ (`NFR-FS-01`) dan latensi $\le 5$ detik (`NFR-PE-01`), dilakukan evaluasi terhadap tiga opsi arsitektur komponen AI:

| Kriteria Evaluasi | Opsi 1: Modul AI Lokal di Backend PHP *(Rekomendasi)* | Opsi 2: Microservice Python Terpisah (Flask/FastAPI + Scikit-Learn) | Opsi 3: External Cloud AI / LLM API |
| :--- | :--- | :--- | :--- |
| **Akurasi** | **Sesuai target ($\ge 80\%$)** karena algoritma TF-IDF + Cosine Similarity + K-NN ($K=14$) bersifat deterministik dan identik dengan acuan riset. | **Sesuai target ($\ge 80\%$)** dengan perilaku matematis yang sama. | Tinggi, tetapi tidak menggunakan metode K-NN $K=14$ yang ditetapkan pada SRS dan rentan halusinasi tanpa fine-tuning. |
| **Latensi** | **Sangat rendah ($< 1\text{--}2$ detik)** untuk 50–100 data latih karena diproses langsung di memori PHP tanpa overhead HTTP antar-service. | **Rendah ($1\text{--}3$ detik)**, tetapi ada tambahan overhead komunikasi HTTP lokal PHP $\leftrightarrow$ Python. | **Sedang–Tinggi ($2\text{--}8$ detik)**, bergantung pada koneksi internet dan antrean server eksternal. |
| **Biaya** | **Rp 0 (Gratis)**, berjalan pada satu lingkungan server PHP-MySQL standar. | **Rp 0**, tetapi membutuhkan resource RAM/CPU tambahan untuk menjalankan dua runtime server sekaligus. | **Berbayar** (biaya token/API call) dan membutuhkan koneksi internet terus-menerus. |
| **Privasi Data** | **Sangat Tinggi**, isi surat masuk desa tidak pernah keluar dari server lokal instansi. | **Sangat Tinggi**, seluruh data tetap berada di server lokal. | **Rendah**, isi surat internal desa dikirim ke server pihak ketiga. |
| **Effort Implementasi** | **Rendah–Sedang**, cukup satu stack (PHP + MySQL) sehingga mudah di-deploy dan diuji dalam 1 semester. | **Tinggi**, tim harus mengelola dua codebase, dua environment, dan sinkronisasi antar-service. | **Rendah**, tetapi melanggar batasan SRS (`BR-15`, `BR-16`). |

**Keputusan & Justifikasi:**
Tim memilih **Opsi 1 (Modul AI Lokal terintegrasi di Backend PHP)**. Pendekatan ini memenuhi seluruh kebutuhan matematis K-NN ($K=14$) dengan biaya nol dan privasi penuh karena data surat tidak meninggalkan server lokal, sementara alternatif microservice Python dinilai menambah kompleksitas deployment untuk ukuran dataset prototype yang hanya 50–100 dokumen (`ASUMSI-04`).

---

## 3. Aliran Data End-to-End Fitur AI (termasuk Fallback)

Aliran data fitur **Auto-Classification Surat Masuk** berjalan secara sinkron (*request-response*) saat petugas menginputkan atau mengunggah surat masuk:

```mermaid
flowchart LR
    A["1. Input Surat\n(Teks / PDF / Scan)"] --> B{"2. Validasi & Ekstraksi Teks"}
    B -->|Teks Kosong / File Rusak| FB1["Fallback: Peringatan Input\n& Input Kategori Manual"]
    B -->|Teks Valid| C["3. Preprocessing\n(Case Folding, Tokenisasi,\nStopword Removal, Stemming)"]
    C -->|Token Bersih| D{"4. Cek Dataset Latih\n(Min. 14 Data Terlabel)"}
    D -->|Data Latih Kurang / Error DB| FB2["Fallback: Lewati AI\n& Aktifkan Pilihan Manual"]
    D -->|Data Latih Tersedia| E["5. Feature Extraction\n(Hitung Bobot TF-IDF)"]
    E --> F["6. Inference\n(Cosine Similarity & K-NN K=14)"]
    F -->|Timeout > 5 dtk / Similarity = 0| FB3["Fallback: Status 'Tidak Terklasifikasi'\n& Pilihan Manual Petugas"]
    F -->|Prediksi Berhasil| G["7. Postprocessing\n(Mapping Kelas: Instansi, Lembaga,\nMasyarakat, Pribadi)"]
    G --> H["8. Output & Verifikasi Petugas\n(Setujui atau Koreksi Kategori)"]
    H --> I[("9. Penyimpanan Final\nke Tabel Arsip MySQL")]
```

### Rincian Tahapan & Titik Fallback

1. **Input (`FR-AI-01`, `FR-SRT-01..02`):** Petugas mengisi metadata surat masuk dan memasukkan isi/perihal surat atau mengunggah file PDF/gambar hasil scan.
2. **Validasi & Ekstraksi (`[ASUMSI-HLD-01]`):** Sistem mengekstrak teks dari dokumen apabila input berupa file PDF berbasis teks. *Titik Fallback 1:* Jika file berupa gambar hasil scan murni tanpa lapisan teks (*non-searchable PDF/image*) atau teks kosong, sistem tidak menghentikan penyimpanan surat, melainkan meminta petugas mengisi ringkasan teks secara manual atau langsung memilih kategori surat secara manual.
3. **Preprocessing (`FR-AI-02..04`, `BR-06`):** Teks diubah menjadi huruf kecil (*case folding*), dipecah menjadi token kata (*tokenisasi*), dibersihkan dari kata umum (*stopword removal* Bahasa Indonesia), dan diubah ke kata dasar menggunakan algoritma **Stemming Nazief & Adriani**.
4. **Pengecekan Dataset Latih (`FR-AI-10`, `BR-14`):** Sistem memuat korpus surat terlabel dari tabel `dataset_latih` (target awal 50–100 data). *Titik Fallback 2:* Jika jumlah data latih di database kurang dari nilai $K=14$ atau gagal dimuat, modul AI mengembalikan status `AI_UNAVAILABLE` sehingga form beralih ke mode manual.
5. **TF-IDF & Inference K-NN (`FR-AI-05..07`, `BR-05..08`):** Sistem menghitung bobot TF-IDF dokumen baru terhadap kosakata data latih, menghitung nilai *Cosine Similarity* dengan seluruh dokumen latih, mengurutkan 14 tetangga terdekat ($K=14$), dan melakukan pemungutan suara mayoritas (*majority voting*).
6. **Postprocessing & Timeout Guard (`FR-AI-08`, `NFR-PE-01`):** Proses dibatasi waktu eksekusi maksimal **5 detik**. *Titik Fallback 3:* Apabila proses melebihi batas waktu 5 detik atau seluruh nilai *Cosine Similarity* bernilai $0$ (tidak ada irisan kata sama sekali dengan data latih), sistem menandai hasil rekomendasi sebagai `Perlu Review Manual` tanpa memblokir alur kerja petugas.
7. **Verifikasi & Penyimpanan (`FR-VER-01..04`, `BR-02`, `BR-03`):** Hasil prediksi AI ditampilkan sebagai **rekomendasi awal**. Petugas wajib meninjau lalu menyetujui atau mengoreksi kategori sebelum sistem menyimpan record surat beserta status verifikasinya ke database MySQL.

---

## 4. Kontrak Antarkomponen Tingkat Tinggi

| Jalur Komunikasi | Pemicu / Event | Format Data | Kontrak Utama |
| :--- | :--- | :--- | :--- |
| **Client UI $\rightarrow$ Auth Module** | Pengguna menekan tombol Login | Request: JSON (`username`, `password`)<br>Response: JSON (`status`, `role`, `session_token`) | Memvalidasi kredensial dan menginisialisasi sesi terotorisasi (`FR-AUTH-01..03`). |
| **Client UI $\rightarrow$ Surat Masuk Module** | Petugas menyimpan form surat masuk + dokumen | Request: `multipart/form-data` (metadata surat, `teks_surat`, `file_dokumen`)<br>Response: JSON (`surat_id`, `ai_recommendation`, `latency_ms`) | Menyimpan berkas fisik ke storage, memicu AI Module, dan mengembalikan rekomendasi kategori (`FR-SRT-01..02`). |
| **Surat Masuk Module $\rightarrow$ AI Classification Module** | Internal function/service call saat `teks_surat` tersedia | Input: `string $rawText`, `int $k = 14`<br>Output: `ClassificationResult` (`predicted_category`, `confidence_score`, `top_neighbors`, `status`, `duration_ms`) | Menjalankan pipeline preprocessing hingga K-NN secara atomik tanpa mengubah state database secara langsung (`FR-AI-01..10`). |
| **Client UI $\rightarrow$ Verifikasi Module** | Petugas mengonfirmasi atau mengubah kategori hasil AI | Request: JSON (`surat_id`, `kategori_final`, `status_verifikasi`)<br>Response: JSON (`status`, `updated_record`) | Memperbarui `kategori_final` pada arsip dan mencatat apakah terjadi koreksi manual (`FR-VER-01..04`). |
| **Client UI $\rightarrow$ Kependudukan & Suket Module** | Perangkat desa mengelola warga atau mencetak SKL/SKM/SKP/SKD | Request: JSON (data penduduk / parameter jenis surat)<br>Response: JSON / Stream PDF (`file_url` / dokumen siap cetak) | Memvalidasi keunikan NIK & nomor surat, menyimpan mutasi, dan merender dokumen surat keterangan (`FR-PDD-01..08`, `FR-SKL/SKM/SKP/SKD-01`). |

---

## 5. Security & Privacy by Design

Penempatan kontrol keamanan dan privasi diturunkan langsung dari `NFR-SEC-01`, `NFR-SEC-02`, `NFR-SEC-03`, dan aturan bisnis `BR-09` s.d. `BR-13`:

1. **Autentikasi & Manajemen Sesi (`NFR-SEC-01`):**
   * Kata sandi pengguna disimpan menggunakan algoritma hashing satu arah yang kuat (`password_hash()` dengan Bcrypt/Argon2 di PHP), bukan *plain text*.
   * Sesi pengguna dilindungi dengan regenerasi *Session ID* saat login berhasil serta flag cookie `HttpOnly` dan `SameSite=Strict` untuk mencegah pembajakan sesi (*session hijacking* / XSS).
2. **Otorisasi Berbasis Peran / RBAC (`NFR-SEC-02`, `BR-12`):**
   * Setiap endpoint dan halaman dilindungi middleware pengecekan role:
     * **Administrator:** Manajemen akun & role pengguna (`FR-AUTH-04`).
     * **Petugas Kesekretariatan:** Pengelolaan surat masuk, pencarian arsip, dan verifikasi klasifikasi AI (`FR-SRT-*`, `FR-VER-*`).
     * **Perangkat Desa:** Pengelolaan data kependudukan dan pembuatan surat keterangan (`FR-PDD-*`, `FR-SK*-01`).
     * **Pimpinan:** Akses baca (*read-only*) terhadap dashboard dan laporan (`FR-DASH-01`, `FR-LAP-*`).
3. **Perlindungan Data Sensitif Kependudukan & Arsip (`NFR-SEC-03`, `BR-13`):**
   * Data kependudukan (NIK, alamat, riwayat kelahiran/kematian/perpindahan) dan berkas surat masuk hanya dapat diakses oleh role yang berwenang.
   * Direktori penyimpanan file upload surat masuk dikonfigurasi agar tidak dapat diakses langsung melalui URL publik tanpa melewati skrip otorisasi PHP.
   * Seluruh kueri database menggunakan **Prepared Statements (PDO / MySQLi)** untuk mencegah *SQL Injection*, dan seluruh output HTML di-escape untuk mencegah *Cross-Site Scripting (XSS)*.
4. **Logging & Auditabilitas (`NFR-PE-02`, `[ASUMSI-HLD-02]`):**
   * Sistem mencatat waktu eksekusi proses utama (login, pencarian arsip, klasifikasi AI dalam milidetik) pada tabel log evaluasi prototype guna memverifikasi pencapaian target latensi $\le 5$ detik (`NFR-PE-01`).
   * Log aktivitas tidak menyimpan kata sandi maupun isi lengkap dokumen rahasia dalam bentuk teks terbuka.

---

## 6. Lingkungan Deployment

Sesuai konstrain prototype 1 semester dan stack PHP-MySQL (`srs.md` Bagian 2.3), lingkungan deployment dibagi menjadi tiga tahap ringkas:

| Lingkungan | Tujuan | Spesifikasi & Konfigurasi |
| :--- | :--- | :--- |
| **Development** | Pengembangan fitur, pengujian unit pipeline NLP/K-NN, dan debugging lokal oleh tim pengembang. | Localhost pada komputer pengembang (Laragon / XAMPP: Apache/Nginx, PHP 8.x, MySQL 8.0), menggunakan dataset latih dummy/awal terlabel (50–100 data). |
| **Staging / Testing** | Pengujian integrasi, Black-Box Testing (`NFR-REL-01`), pengukuran akurasi K-NN $K=14$ (`NFR-FS-01`), pengukuran latensi (`NFR-PE-01`), dan uji usability (`NFR-USE-01`). | Server lokal terisolasi / VPS ringan / hosting PHP-MySQL dengan konfigurasi identik produksi, menggunakan dataset uji terpisah untuk evaluasi akurasi $\ge 80\%$. |
| **Production (Prototype Demo)** | Demonstrasi akhir semester dan uji coba operasional terbatas pada lingkungan instansi/desa mitra. | Web server lokal instansi atau shared/cloud hosting PHP-MySQL standar dengan HTTPS aktif, backup database MySQL terjadwal (`ASUMSI-07`), dan hak akses akun terpisah per role. |
