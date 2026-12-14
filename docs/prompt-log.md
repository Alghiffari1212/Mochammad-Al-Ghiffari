# PROMPT LOG — PERTEMUAN 04 (HLD $\rightarrow$ LLD AWAL)

**Proyek:** Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI  
**Tahap:** Pertemuan 04 — High-Level Design (HLD) & Low-Level Design (LLD) Awal  
**Tanggal:** 14 Desember 2026

---

## 1. Log Tahap 1 — Penyusunan High-Level Design (`docs/hld.md`)

### 1.1 Prompt yang Digunakan
* **Peran:** Software Architect Senior untuk aplikasi Mobile/Web berfitur AI.
* **Konteks yang Diberikan:**
  * Dokumen `prd.md` (Problem statement, bukti fakta riset BPCB Jatim & Desa Gumelem Wetan, target user, scope MoSCoW, asumsi `ASUMSI-01` s.d. `ASUMSI-07`).
  * Dokumen `srs.md` (Stack: Website, PHP, MySQL, JavaScript; Metode AI: Text Mining + TF-IDF + Cosine Similarity + K-NN $K=14$ dengan 4 kategori `Instansi`, `Lembaga`, `Masyarakat`, `Pribadi`; 34 FR dan 9 NFR termasuk akurasi `NFR-FS-01` $\ge 80\%$ dan latensi `NFR-PE-01` $\le 5$ detik).
  * Dokumen `user-stories.md` (35 User Stories beserta Acceptance Criteria).
  * Konstrain: Prototype 1 semester, 1 fitur AI inti, biaya minimal, tanpa GPU/LLM/API eksternal.
* **Instruksi Output:** Menyusun diagram arsitektur Mermaid, deskripsi komponen & tabel trade-off teknologi AI, aliran data end-to-end fitur AI beserta titik fallback, kontrak antarkomponen tingkat tinggi, penempatan security & privacy by design, dan lingkungan deployment.

### 1.2 Ringkasan Hasil & Catatan Verifikasi Manual Tim
* **Diagram & Komponen:** Arsitektur disusun dalam pola *Layered Client-Server* (Web Browser $\leftrightarrow$ PHP Backend $\leftrightarrow$ Internal AI Module $\leftrightarrow$ MySQL & Local File Storage) tanpa layanan eksternal sesuai `BR-15` dan `BR-16`.
* **Trade-Off AI:** Membandingkan modul AI lokal PHP vs microservice Python terpisah vs cloud API. Dipilih modul lokal PHP karena biaya nol, privasi penuh data desa, dan latensi rendah ($< 1\text{--}2$ detik) untuk dataset awal 50–100 dokumen.
* **Checklist Review HLD:**
  * [x] Seluruh fitur *Must Have* pada SRS & User Stories terwakili dalam komponen dan aliran data.
  * [x] Alur end-to-end AI sudah memuat 3 titik fallback (teks kosong/scan non-teks, dataset latih $< 14$, dan timeout $> 5$ detik / similarity $0$).
  * [x] Asumsi teknis tambahan ditandai secara eksplisit (`[ASUMSI-HLD-01]`, `[ASUMSI-HLD-02]`).
  * [x] Tidak ada detail level kode/SQL DDL di dalam dokumen HLD.

---

## 2. Log Tahap 2 — Penyusunan Low-Level Design Awal (`docs/lld-awal.md`)

### 2.1 Prompt yang Digunakan
* **Peran:** Software Engineer Senior (PHP, MySQL, JavaScript).
* **Konteks yang Diberikan:**
  * Daftar `FR` prioritas *Must Have* dan `NFR` dari `srs.md`.
  * Komponen arsitektur dan kontrak tingkat tinggi dari `hld.md`.
* **Instruksi Output:** Menyusun desain class/modul untuk 3 fitur *Must Have* utama (termasuk modul AI), skema database MySQL lengkap dengan constraint, spesifikasi endpoint API dengan contoh JSON & kode error, sequence diagram fitur AI beserta penanganan timeout/kegagalan, rancangan error handling & fallback, serta matriks traceability LLD $\leftrightarrow$ FR/NFR.

### 2.2 Ringkasan Hasil & Catatan Verifikasi Manual Tim
* **Desain Class & Skema DB:** Dibuat spesifikasi class berbahasa Inggris (`TextPreprocessor`, `TfIdfVectorizer`, `KnnClassifierService`, `SuratMasukService`, `CivilAdministrationService`) beserta 7 tabel MySQL (`users`, `dataset_latih`, `surat_masuk`, `penduduk`, `mutasi_penduduk`, `surat_keterangan`, `system_logs`) dengan constraint `UNIQUE` pada `nik` (`FR-PDD-07`) dan `nomor_surat` (`FR-PDD-08`).
* **Penandaan Keputusan Teknis:** Tiga pilihan library PHP yang belum dikunci di SRS ditandai menggunakan tag `[KEPUTUSAN TIM: ...]` (pilihan library stemming Nazief & Adriani, PDF text parser, dan metode cetak surat keterangan).
* **Checklist Review LLD Awal:**
  * [x] Seluruh elemen desain dipetakan kembali ke ID `FR` dan `NFR` pada tabel traceability tanpa mengubah requirement SRS.
  * [x] Setiap endpoint inti memiliki contoh request/response JSON dan daftar kode error (`400`, `401`, `403`, `404`, `409`, `422`, `500`).
  * [x] Sequence diagram AI sudah mencakup validasi input, batas waktu $\le 5000\text{ ms}$ (`NFR-PE-01`), dan pengalihan ke mode manual saat gagal.
