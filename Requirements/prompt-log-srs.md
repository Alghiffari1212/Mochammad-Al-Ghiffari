Markdown

```
[Peran]
Kamu adalah Senior Requirements Analyst untuk produk Mobile/Web berbasis AI.

[Tugas]
Ubah PRD berikut menjadi DRAF SRS (Software Requirements Specification) ringkas yang terstruktur, presisi, dan sepenuhnya teruji/tertelusuri (traceable).

[Konteks]
  PRD hasil revisi : 
  ---
  JUDUL PRODUK: Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI
  PLAFORM & STACK: Website — PHP, MySQL, JavaScript
  FITUR AI INTI: Auto-Classification Surat Masuk menggunakan Text Mining (Tokenisasi, Stopword Removal, Stemming Nazief & Adriani) + Pembobotan TF-IDF + Cosine Similarity + K-Nearest Neighbor (K-NN) dengan nilai K=14. Kategori keluaran: Instansi, Lembaga, Masyarakat, dan Pribadi.
  
  BUKTI FAKTA & RISET:
  1. FAKTA-1: Pengelolaan arsip manual di Balai Pelestarian Cagar Budaya Jatim memicu kendala pencarian dokumen & keterlambatan distribusi.
  2. FAKTA-2: Klasifikasi K-NN (TF-IDF & Cosine Similarity, K=14) menghasilkan akurasi 80% pada 60 data uji (50 data training, 10 data testing).
  3. FAKTA-3: Kesalahan klasifikasi terjadi pada dokumen dengan istilah ambigu/tumpang tindih antar kategori.
  4. FAKTA-4: Pengolahan data kependudukan (pencatatan, kelahiran, kematian, pindah) di Desa Gumelem Wetan masih bersifat pembukuan manual.
  5. FAKTA-5: Sistem administrasi kependudukan terotomatisasi memiliki tingkat usability 82,125% dan pengujian Black-Box berhasil 100%.

  SCOPE FITUR PRD (MoSCoW):
  - Must Have: Login & manajemen pengguna, Pengelolaan surat masuk, Pencarian arsip, ★ Auto-Classification Surat Masuk (Preprocessing, TF-IDF, Cosine Similarity, K-NN K=14), Verifikasi/Koreksi manual hasil klasifikasi oleh petugas, Pengelolaan data kependudukan, Pembuatan/pencetakan surat keterangan (Domisili, Kelahiran, Kematian, Pindah).
  - Should Have: Dashboard administrasi, Laporan administrasi kependudukan & arsip.
  - Could Have: Filter arsip berbasis kategori, Riwayat perubahan data.
  - Won't Have: AI real-time/streaming, Model AI kompleks berbasis GPU (CNN/LLM), Integrasi API eksternal nasional, Aplikasi mobile native.
  ---

  Acuan kualitas   : ISO/IEC 25010 (Karakteristik relevan: Functional Suitability, Performance Efficiency, Usability, Security, Reliability, Maintainability).
  Prioritas        : MoSCoW.
  Platform & stack : Website — PHP, MySQL, JavaScript.

[Format output]
  1) Tujuan, Scope, Definisi Istilah:
     - Jelaskan tujuan dokumen SRS dan batas-batas sistem.
     - Tabel Istilah/Glosarium (termasuk TF-IDF, Cosine Similarity, K-NN, Preprocessing, SKL/SKM/SKP).

  2) Deskripsi Umum Sistem:
     - Target User & Stakeholder.
     - Lingkungan Operasi (Browser, Web Server PHP, DB MySQL).
     - Asumsi & Dependensi Operasional.

  3) Functional Requirements (FR):
     - Gunakan Tabel: | ID | Deskripsi Kebutuhan (Pola Mandatori) | Prioritas (MoSCoW) | Metode Verifikasi (Test/Demo/Inspection/Analysis) |
     - WAJIB gunakan pola kalimat: "Sistem harus dapat <aksi> <objek> saat <kondisi> → <output>".
     - Mencakup semua modul: Auth, Pengelolaan Surat, Pipeline AI Classification, Verifikasi Manual, Data Kependudukan, Pencetakan Surat, Dashboard/Laporan.

  4) Non-Functional Requirements (NFR):
     - Gunakan Tabel: | ID | Kategori ISO/IEC 25010 | Metrik & Target Spesifik | Kondisi Ukur / Konteks |
     - Wajib mencakup metrik berikut:
       * Akurasi AI (Target: ≥ 80% pada K=14).
       * Latensi AI / Respon Sistem (Target latensi klasifikasi teks).
       * Keamanan & Hak Akses (Authentication & Role-Based Access).
       * Privasi Data Kependudukan & Surat.
       * Usability (Target skor usability ≥ 80% / 82,125%).

  5) Kebutuhan Data Minimum Fitur AI:
     - Tabel spesifikasi input-output model: Format data input (PDF/Scan/Teks mentah), Tahapan Preprocessing, Vektor TF-IDF, Matriks Cosine Similarity, hingga Output Label Kelas (Instansi, Lembaga, Masyarakat, Pribadi).
     - Spesifikasi data latih minimum (50–100 dataset terlabel).

  6) Aturan Bisnis (Business Rules / BR):
     - Aturan yang diturunkan dari riset (misal: Alur penetapan kelas AI vs Keputusan akhir Petugas jika terjadi konflik/ambiguitas, Validasi keunikan NIK/No.Surat).

  7) Matriks Traceability (Keterkaitan):
     - Tabel yang menghubungkan: | ID FR / NFR | Fitur PRD Terkait | Bukti / Dasar Riset (FAKTA 1-5) |

[Aturan Strict]
  - Setiap FR/NFR harus dapat ditelusuri langsung ke PRD atau Fakta Riset (FAKTA 1–5). Dilarang menambah kebutuhan fungsional tanpa bukti/dasar yang jelas.
  - JANGAN masuk ke detail solusi arsitektur tingkat rendah/tinggi, kodingan PHP/JS, DFD, ERD, atau perancangan UI/UX visual secara spesifik (Stop pada batasan kebutuhan/spesifikasi fungsional - arsitektur adalah domain HLD/LLD).
  - Gunakan Bahasa Indonesia baku, ilmiah, dan format Markdown yang rapi.

```