# DRAFT ACCEPTANCE CRITERIA

## Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI

### Konvensi Pengujian

* **Batas waktu non-AI:** operasi CRUD, pencarian, penyimpanan, dan tampilan data ≤ **3.0 detik**.
* **Batas waktu AI:** sejak input dikirim ke pipeline AI sampai rekomendasi/status AI tampil ≤ **5.0 detik**.
* **Timeout AI:** apabila pemrosesan melebihi **10.0 detik**, sistem mengaktifkan fallback manual.
* **Pipeline AI:** Tokenisasi → Stopword Removal → Stemming Nazief & Adriani → TF-IDF → Cosine Similarity → K-NN **K=14**.
* **Similarity < 0.35:** status **"Ambigu / Perlu Verifikasi Manual"**.
* **Similarity = 0.35:** termasuk **"Rekomendasi AI Terbentuk"** apabila skor tersebut merupakan skor tertinggi dan unik.
* **Similarity tertinggi sama/imbang antar kategori:** status **"Ambigu / Perlu Verifikasi Manual"**.
* **Kategori valid:** **Instansi, Lembaga, Masyarakat, Pribadi**.
* **Akurasi model:** target pengujian **≥80%** pada dataset pengujian berlabel.
* **Timeout fallback message:**
  **"Gagal memproses AI secara otomatis: Waktu tunggu habis. Silakan pilih kategori secara manual."**

---

# EPIK 1 — AUTHENTICATION & USER MANAGEMENT

## US-AUTH-01 - Login ke Sistem

**Usulan Metode Uji**: End-to-End System Test / User Acceptance Test (UAT)

### Scenario 1: Login dengan Kredensial Valid — Happy Path

**Given** pengguna memiliki akun aktif dan berada pada halaman login
**When** pengguna memasukkan username/email dan password yang valid lalu menekan tombol Login
**Then** sistem melakukan autentikasi dan menampilkan halaman dashboard sesuai role dalam waktu ≤ **3.0 detik**

### Scenario 2: Login dengan Kredensial Tidak Valid — Negative

**Given** pengguna berada pada halaman login
**When** pengguna memasukkan username/email atau password yang salah
**Then** sistem menolak autentikasi, tetap berada pada halaman login, dan menampilkan pesan kesalahan dalam waktu ≤ **3.0 detik**

---

## US-AUTH-02 - Validasi Kredensial Login

**Usulan Metode Uji**: Unit Test / Integration Test

### Scenario 1: Kredensial Lengkap dan Valid

**Given** field username/email dan password telah tersedia
**When** pengguna mengirimkan form login dengan data yang sesuai akun aktif
**Then** sistem menghasilkan status autentikasi berhasil dalam waktu ≤ **3.0 detik**

### Scenario 2: Field Login Kosong

**Given** pengguna berada pada halaman login
**When** pengguna menekan Login tanpa mengisi username/email atau password
**Then** sistem menolak form dan menampilkan validasi pada field yang kosong dalam waktu ≤ **3.0 detik**

---

## US-AUTH-03 - Pembatasan Akses Berdasarkan Role

**Usulan Metode Uji**: Integration Test / End-to-End System Test

### Scenario 1: Akses Fitur Sesuai Role

**Given** pengguna telah login sebagai Petugas Kesekretariatan
**When** pengguna membuka menu pengelolaan surat masuk
**Then** sistem memberikan akses terhadap fitur yang diperbolehkan untuk role tersebut dalam waktu ≤ **3.0 detik**

### Scenario 2: Akses Fitur yang Tidak Diizinkan

**Given** pengguna telah login dengan role yang tidak memiliki hak terhadap suatu fitur
**When** pengguna mencoba membuka URL atau menu fitur tersebut
**Then** sistem menolak akses dan tidak menampilkan data yang tidak menjadi hak role pengguna dalam waktu ≤ **3.0 detik**

---

## US-AUTH-04 - Pengelolaan Akun Pengguna oleh Administrator

**Usulan Metode Uji**: Integration Test / UAT

### Scenario 1: Administrator Menambahkan Akun

**Given** Administrator telah login dan memiliki hak pengelolaan pengguna
**When** Administrator memasukkan data akun valid dan memilih salah satu role yang tersedia
**Then** sistem menyimpan akun baru dan menampilkannya pada daftar pengguna dalam waktu ≤ **3.0 detik**

### Scenario 2: Data Akun Tidak Valid

**Given** Administrator berada pada form tambah pengguna
**When** Administrator memasukkan data wajib yang kosong atau username/email yang sudah terdaftar
**Then** sistem menolak penyimpanan dan menampilkan pesan validasi dalam waktu ≤ **3.0 detik**

---

# EPIK 2 — PENGELOLAAN SURAT MASUK & ARSIP

## US-SRT-01 - Mencatat Surat Masuk

**Usulan Metode Uji**: Integration Test / UAT

### Scenario 1: Mencatat Surat Masuk Valid

**Given** Petugas Kesekretariatan telah login dan form surat masuk tersedia
**When** Petugas mengisi nomor surat, tanggal, pengirim, perihal, dan data wajib lainnya dengan format valid
**Then** sistem menyimpan data surat masuk dan menampilkan data tersebut pada daftar arsip dalam waktu ≤ **3.0 detik**

### Scenario 2: Data Wajib Tidak Lengkap

**Given** Petugas berada pada form pencatatan surat masuk
**When** Petugas mengirim form dengan minimal satu field wajib kosong
**Then** sistem menolak penyimpanan dan menampilkan validasi field terkait dalam waktu ≤ **3.0 detik**

---

## US-SRT-02 - Mengunggah Dokumen Surat Masuk

**Usulan Metode Uji**: Integration Test

### Scenario 1: Upload Dokumen Valid

**Given** Petugas telah mengisi data surat masuk dan memiliki dokumen dalam format yang didukung sistem
**When** Petugas mengunggah dokumen dengan ukuran maksimal **2 MB**
**Then** sistem menyimpan dokumen dan menghubungkannya dengan data surat dalam waktu ≤ **3.0 detik**

### Scenario 2: File Melebihi Batas Ukuran

**Given** Petugas berada pada form upload surat
**When** Petugas mengunggah file dengan ukuran > **2 MB**
**Then** sistem menolak file dan menampilkan pesan validasi ukuran file dalam waktu ≤ **3.0 detik**

---

## US-SRT-03 - Melihat Daftar dan Detail Arsip Surat

**Usulan Metode Uji**: End-to-End System Test

### Scenario 1: Melihat Daftar Arsip

**Given** terdapat minimal 1 data surat masuk pada database
**When** Petugas membuka menu Arsip Surat
**Then** daftar surat tampil beserta informasi utama dalam waktu ≤ **3.0 detik**

### Scenario 2: Membuka Detail Arsip

**Given** daftar arsip berisi data surat yang tersimpan
**When** Petugas memilih salah satu surat
**Then** sistem menampilkan detail surat dan dokumen terkait dalam waktu ≤ **3.0 detik**

---

## US-SRT-04 - Mencari Arsip Surat

**Usulan Metode Uji**: Integration Test / UAT

### Scenario 1: Pencarian dengan Data yang Cocok

**Given** database memiliki arsip dengan nomor surat atau pengirim tertentu
**When** Petugas memasukkan kata kunci yang sesuai pada fitur pencarian
**Then** sistem menampilkan data yang sesuai dalam waktu ≤ **3.0 detik**

### Scenario 2: Pencarian Tanpa Hasil

**Given** Petugas berada pada halaman pencarian arsip
**When** Petugas memasukkan kata kunci yang tidak terdapat pada database
**Then** sistem menampilkan hasil kosong dan pesan bahwa data tidak ditemukan dalam waktu ≤ **3.0 detik**

---

# EPIK 3 — AI AUTO-CLASSIFICATION SURAT MASUK ★

## US-AI-01 - Memasukkan Teks Surat untuk Klasifikasi AI

**Usulan Metode Uji**: Integration Test / End-to-End System Test

### Scenario 1: Input Teks Valid

**Given** Petugas telah login dan berada pada form surat masuk
**When** Petugas memasukkan teks surat yang dapat diproses dan mengirimkannya ke AI
**Then** sistem menerima teks dan memulai pipeline AI dalam waktu ≤ **3.0 detik**

### Scenario 2: Input Teks Kosong

**Given** Petugas berada pada form klasifikasi AI
**When** Petugas menjalankan klasifikasi tanpa memasukkan teks
**Then** sistem menolak proses dan menampilkan validasi input dalam waktu ≤ **3.0 detik**

### Scenario 3: Edge Case — Similarity < 0.35 atau Imbang

**Given** teks surat memiliki istilah tumpang tindih sehingga skor similarity tertinggi < **0.35** atau skor tertinggi sama pada minimal 2 kategori
**When** pipeline K-NN **K=14** mengeksekusi data
**Then** sistem menetapkan status **"Ambigu / Perlu Verifikasi Manual"** dan menampilkannya dalam waktu ≤ **5.0 detik**

### Scenario 4: System Failure — Timeout > 10.0 Detik

**Given** koneksi/server menyebabkan pemrosesan AI berlangsung > **10.0 detik**
**When** Petugas menjalankan klasifikasi
**Then** sistem menghentikan proses AI, menampilkan pesan **"Gagal memproses AI secara otomatis: Waktu tunggu habis. Silakan pilih kategori secara manual."**, dan mengaktifkan input kategori manual

---

## US-AI-02 - Melakukan Tokenisasi Teks Surat

**Usulan Metode Uji**: Unit Test / Integration Test

### Scenario 1: Tokenisasi Teks Valid

**Given** sistem menerima teks surat yang tidak kosong
**When** proses tokenisasi dijalankan sebagai tahap pertama pipeline
**Then** sistem memecah teks menjadi token dan meneruskannya ke tahap Stopword Removal tanpa menghasilkan error dalam waktu ≤ **5.0 detik**

### Scenario 2: Teks Tidak Memiliki Token Valid

**Given** input hanya berisi karakter yang tidak menghasilkan token teks
**When** proses tokenisasi dijalankan
**Then** sistem menandai input sebagai tidak dapat diproses dan tidak menghasilkan kategori AI yang valid dalam waktu ≤ **5.0 detik**

### Scenario 3: Edge Case — Similarity < 0.35 atau Imbang

**Given** input telah melewati tokenisasi dan menghasilkan teks yang secara keseluruhan ambigu terhadap kategori
**When** pipeline K-NN **K=14** menyelesaikan klasifikasi
**Then** sistem menetapkan **"Ambigu / Perlu Verifikasi Manual"** apabila similarity tertinggi < **0.35** atau terdapat skor tertinggi yang imbang, dengan total waktu ≤ **5.0 detik**

### Scenario 4: System Failure — Timeout > 10.0 Detik

**Given** pipeline AI tidak memperoleh respons dalam waktu > **10.0 detik**
**When** klasifikasi dijalankan
**Then** sistem mengaktifkan fallback manual dan menampilkan pesan timeout yang telah ditentukan

---

## US-AI-03 - Melakukan Stopword Removal

**Usulan Metode Uji**: Unit Test / Integration Test

### Scenario 1: Penghapusan Stopword

**Given** hasil tokenisasi mengandung token yang termasuk stopword
**When** tahap Stopword Removal dijalankan
**Then** sistem menghapus stopword berdasarkan daftar stopword yang digunakan dan meneruskan token relevan ke tahap stemming dalam waktu ≤ **5.0 detik**

### Scenario 2: Input Token Kosong

**Given** seluruh token hasil tokenisasi termasuk stopword
**When** Stopword Removal dijalankan
**Then** sistem menghasilkan kondisi data kosong/tidak memadai dan tidak menghasilkan kategori valid secara otomatis

### Scenario 3: Edge Case — Similarity < 0.35 atau Imbang

**Given** hasil preprocessing menghasilkan fitur yang memiliki similarity tertinggi < **0.35** atau similarity tertinggi sama antar kategori
**When** pipeline K-NN **K=14** dijalankan
**Then** status akhir adalah **"Ambigu / Perlu Verifikasi Manual"** dalam waktu ≤ **5.0 detik**

### Scenario 4: System Failure — Timeout > 10.0 Detik

**Given** pemrosesan pipeline AI melebihi **10.0 detik**
**When** sistem masih menunggu hasil klasifikasi
**Then** sistem menghentikan proses otomatis, menampilkan pesan timeout, dan menyediakan kategori manual

---

## US-AI-04 - Melakukan Stemming Nazief & Adriani

**Usulan Metode Uji**: Unit Test / Integration Test

### Scenario 1: Stemming Teks Bahasa Indonesia

**Given** hasil Stopword Removal berisi kata berimbuhan bahasa Indonesia
**When** Stemming Nazief & Adriani dijalankan
**Then** sistem mengubah kata menjadi bentuk dasar sesuai algoritma dan melanjutkan pipeline dalam waktu ≤ **5.0 detik**

### Scenario 2: Input Tidak Valid

**Given** data hasil preprocessing tidak memiliki token yang dapat diproses
**When** stemming dijalankan
**Then** sistem tidak menghasilkan error yang menghentikan aplikasi dan tidak memberikan kategori AI valid tanpa data yang memadai

### Scenario 3: Edge Case — Similarity < 0.35 atau Imbang

**Given** hasil stemming menghasilkan representasi teks yang memiliki similarity tertinggi < **0.35** atau skor tertinggi sama antar kategori
**When** K-NN **K=14** melakukan klasifikasi
**Then** sistem menghasilkan status **"Ambigu / Perlu Verifikasi Manual"** dalam waktu ≤ **5.0 detik**

### Scenario 4: System Failure — Timeout > 10.0 Detik

**Given** keseluruhan pipeline AI tidak selesai hingga > **10.0 detik**
**When** sistem menunggu hasil stemming dan klasifikasi
**Then** sistem mengaktifkan fallback manual dan menampilkan pesan timeout yang ditentukan

---

## US-AI-05 - Menghitung TF-IDF

**Usulan Metode Uji**: Unit Test / Integration Test

### Scenario 1: Perhitungan TF-IDF

**Given** token hasil stemming tersedia dan dataset training berlabel tersedia
**When** sistem menjalankan perhitungan TF-IDF
**Then** sistem menghasilkan vektor numerik untuk dokumen input dan data training dalam waktu ≤ **5.0 detik**

### Scenario 2: Data Training Tidak Tersedia

**Given** data training berlabel tidak tersedia atau jumlah data tidak memenuhi dataset yang dikonfigurasi
**When** sistem menjalankan TF-IDF dan klasifikasi
**Then** sistem tidak memberikan kategori AI yang dianggap valid dan menampilkan status/error yang dapat diverifikasi pengguna

### Scenario 3: Edge Case — Similarity < 0.35 atau Imbang

**Given** hasil TF-IDF menghasilkan vektor dengan similarity tertinggi < **0.35** atau skor tertinggi sama antar kategori
**When** K-NN **K=14** melakukan klasifikasi
**Then** sistem menetapkan **"Ambigu / Perlu Verifikasi Manual"** dalam waktu ≤ **5.0 detik**

### Scenario 4: System Failure — Timeout > 10.0 Detik

**Given** perhitungan pipeline melebihi **10.0 detik**
**When** proses klasifikasi masih berlangsung
**Then** sistem menghentikan proses otomatis dan mengaktifkan fallback manual dengan pesan timeout yang ditentukan

---

## US-AI-06 - Menghitung Cosine Similarity

**Usulan Metode Uji**: Unit Test / Integration Test

### Scenario 1: Cosine Similarity Berhasil Dihitung

**Given** vektor TF-IDF dokumen input dan data training tersedia
**When** sistem menghitung Cosine Similarity
**Then** sistem menghasilkan skor similarity untuk kandidat kategori sebelum proses K-NN selesai dalam waktu ≤ **5.0 detik**

### Scenario 2: Vektor Tidak Dapat Dibandingkan

**Given** vektor input tidak memiliki fitur yang dapat dibandingkan dengan dataset
**When** Cosine Similarity dihitung
**Then** sistem tidak menghasilkan kategori otomatis yang valid dan menyediakan mekanisme verifikasi manual

### Scenario 3: Edge Case — Similarity < 0.35 atau Imbang

**Given** skor similarity tertinggi yang dihasilkan < **0.35** atau terdapat minimal 2 kategori dengan skor tertinggi sama
**When** K-NN **K=14** melakukan klasifikasi
**Then** sistem menetapkan status **"Ambigu / Perlu Verifikasi Manual"** dalam waktu ≤ **5.0 detik**

### Scenario 4: System Failure — Timeout > 10.0 Detik

**Given** pipeline AI membutuhkan waktu > **10.0 detik**
**When** proses klasifikasi belum menghasilkan status
**Then** sistem menghentikan proses otomatis dan menampilkan pesan timeout serta dropdown kategori manual

---

## US-AI-07 - Melakukan Klasifikasi Menggunakan K-NN K=14

**Usulan Metode Uji**: Integration Test / End-to-End System Test

### Scenario 1: Klasifikasi dengan K=14

**Given** data TF-IDF dan Cosine Similarity tersedia serta dataset training berlabel tersedia
**When** sistem menjalankan algoritma K-NN dengan **K=14**
**Then** sistem menghasilkan rekomendasi dari salah satu kategori **Instansi, Lembaga, Masyarakat, atau Pribadi** dalam waktu ≤ **5.0 detik**

### Scenario 2: Validasi Akurasi Model

**Given** dataset pengujian berlabel telah disiapkan untuk evaluasi model
**When** model K-NN **K=14** diuji terhadap dataset pengujian
**Then** akurasi klasifikasi yang diperoleh harus **≥80%**

### Scenario 3: Edge Case — Similarity < 0.35 atau Imbang

**Given** skor similarity tertinggi < **0.35** atau terdapat similarity tertinggi yang sama antar 2 kategori
**When** K-NN **K=14** melakukan klasifikasi
**Then** sistem tidak memaksakan satu kategori dan menetapkan **"Ambigu / Perlu Verifikasi Manual"** dalam waktu ≤ **5.0 detik**

### Scenario 4: System Failure — Timeout > 10.0 Detik

**Given** proses K-NN atau pipeline AI belum selesai setelah > **10.0 detik**
**When** klasifikasi masih berjalan
**Then** sistem menghentikan proses AI dan mengaktifkan kategori manual dengan pesan timeout yang ditentukan

---

## US-AI-08 - Menampilkan Hasil Rekomendasi Kategori AI

**Usulan Metode Uji**: End-to-End System Test / UAT

### Scenario 1: Rekomendasi AI Terbentuk

**Given** skor Cosine Similarity tertinggi **≥0.35** dan hanya satu kategori memiliki skor tertinggi
**When** pipeline K-NN **K=14** selesai
**Then** sistem menampilkan status **"Rekomendasi AI Terbentuk"** dan salah satu kategori valid: **Instansi, Lembaga, Masyarakat, atau Pribadi**, dalam waktu total ≤ **5.0 detik**

### Scenario 2: Kategori Output Tidak Valid

**Given** proses klasifikasi telah selesai
**When** sistem menghasilkan label di luar empat kategori yang telah ditentukan
**Then** sistem menolak label tersebut sebagai output final AI dan mengarahkan proses ke verifikasi manual dalam waktu ≤ **5.0 detik**

### Scenario 3: Edge Case — Similarity < 0.35 atau Imbang

**Given** similarity tertinggi < **0.35** atau skor tertinggi sama antar kategori
**When** pipeline K-NN **K=14** selesai
**Then** sistem menampilkan **"Ambigu / Perlu Verifikasi Manual"** dalam waktu ≤ **5.0 detik**

### Scenario 4: System Failure — Timeout > 10.0 Detik

**Given** AI tidak memberikan hasil sampai waktu > **10.0 detik**
**When** proses klasifikasi masih berlangsung
**Then** sistem menampilkan pesan **"Gagal memproses AI secara otomatis: Waktu tunggu habis. Silakan pilih kategori secara manual."** dan mengaktifkan dropdown kategori manual

---

# EPIK 4 — VERIFIKASI & KOREKSI HASIL AI ★

## US-VER-01 - Meninjau Hasil Rekomendasi AI

**Usulan Metode Uji**: End-to-End System Test / UAT

### Scenario 1: Meninjau Rekomendasi Valid

**Given** sistem telah menghasilkan status **"Rekomendasi AI Terbentuk"** dengan similarity ≥ **0.35** dan unik
**When** Petugas membuka hasil klasifikasi
**Then** sistem menampilkan kategori rekomendasi dan nilai similarity dalam waktu ≤ **3.0 detik**

### Scenario 2: Meninjau Hasil Ambigu

**Given** sistem menghasilkan similarity tertinggi < **0.35** atau nilai tertinggi imbang
**When** Petugas membuka hasil klasifikasi
**Then** sistem menampilkan status **"Ambigu / Perlu Verifikasi Manual"** dan menyediakan pilihan kategori manual dalam waktu ≤ **3.0 detik**

### Scenario 3: Edge Case — Similarity < 0.35 atau Imbang

**Given** hasil K-NN **K=14** memiliki similarity tertinggi < **0.35** atau skor sama antar kategori
**When** Petugas membuka hasil AI
**Then** sistem mempertahankan status **"Ambigu / Perlu Verifikasi Manual"** dalam waktu ≤ **5.0 detik** dari selesainya pipeline

### Scenario 4: System Failure — Timeout > 10.0 Detik

**Given** proses AI melebihi **10.0 detik**
**When** Petugas menunggu hasil klasifikasi
**Then** sistem menampilkan pesan timeout dan menyediakan dropdown kategori manual

---

## US-VER-02 - Menyetujui Rekomendasi AI

**Usulan Metode Uji**: End-to-End System Test / UAT

### Scenario 1: Menyetujui Rekomendasi

**Given** hasil AI memiliki similarity ≥ **0.35** dan kategori tertinggi unik
**When** Petugas memilih tombol Setujui
**Then** sistem menyimpan kategori AI sebagai kategori final dan mengubah status menjadi **Terverifikasi** dalam waktu ≤ **3.0 detik**

### Scenario 2: Persetujuan Tanpa Hasil AI

**Given** sistem belum menghasilkan rekomendasi AI
**When** Petugas mencoba menyetujui hasil
**Then** sistem menolak tindakan dan tidak menyimpan kategori sebagai hasil terverifikasi dalam waktu ≤ **3.0 detik**

### Scenario 3: Edge Case — Similarity < 0.35 atau Imbang

**Given** hasil AI berstatus **"Ambigu / Perlu Verifikasi Manual"**
**When** Petugas mencoba menggunakan rekomendasi tanpa memilih kategori final
**Then** sistem meminta Petugas memilih kategori manual dari **Instansi, Lembaga, Masyarakat, atau Pribadi** sebelum penyimpanan

### Scenario 4: System Failure — Timeout > 10.0 Detik

**Given** proses AI mengalami timeout > **10.0 detik**
**When** Petugas mencoba menyetujui hasil otomatis
**Then** sistem tidak menyimpan rekomendasi AI sebagai hasil final dan menyediakan kategori manual

---

## US-VER-03 - Mengoreksi dan Menyimpan Kategori Final

**Usulan Metode Uji**: End-to-End System Test / UAT

### Scenario 1: Koreksi Kategori

**Given** hasil AI tersedia dan Petugas memiliki hak verifikasi
**When** Petugas mengganti kategori AI dengan salah satu kategori valid
**Then** sistem menyimpan kategori pilihan Petugas sebagai kategori final dalam waktu ≤ **3.0 detik** dan status menjadi **Terverifikasi**

### Scenario 2: Kategori Manual Tidak Valid

**Given** Petugas berada pada form koreksi kategori
**When** Petugas mencoba menyimpan kategori selain **Instansi, Lembaga, Masyarakat, atau Pribadi**
**Then** sistem menolak penyimpanan dalam waktu ≤ **3.0 detik**

### Scenario 3: Edge Case — Similarity < 0.35 atau Imbang

**Given** hasil K-NN **K=14** memiliki similarity < **0.35** atau similarity tertinggi imbang
**When** Petugas memilih kategori manual yang valid dan menyimpan hasil
**Then** sistem menyimpan kategori manual sebagai kategori final dan mengubah status menjadi **Terverifikasi** dalam waktu ≤ **3.0 detik**

### Scenario 4: System Failure — Timeout > 10.0 Detik

**Given** proses AI melebihi **10.0 detik**
**When** Petugas memilih kategori manual setelah fallback aktif
**Then** sistem menyimpan kategori manual tanpa menunggu proses AI selesai dalam waktu ≤ **3.0 detik** setelah input manual dikirim

---

# EPIK 5 — PENGELOLAAN DATA KEPENDUDUKAN

## US-PDD-01 - Menambahkan Data Penduduk

**Usulan Metode Uji**: Integration Test / UAT

### Scenario 1: Tambah Data Valid

**Given** Perangkat Desa telah login dan memiliki hak pengelolaan data penduduk
**When** Perangkat Desa mengisi seluruh field wajib dengan data valid
**Then** sistem menyimpan data penduduk dan menampilkannya pada daftar penduduk dalam waktu ≤ **3.0 detik**

### Scenario 2: NIK Sudah Terdaftar

**Given** database telah memiliki penduduk dengan NIK tertentu
**When** Perangkat Desa memasukkan NIK yang sama untuk data penduduk baru
**Then** sistem menolak penyimpanan dan menampilkan pesan bahwa NIK telah terdaftar dalam waktu ≤ **3.0 detik**

---

## US-PDD-02 - Mencari Data Penduduk

**Usulan Metode Uji**: Integration Test / UAT

### Scenario 1: Pencarian Berdasarkan NIK

**Given** database memiliki data penduduk dengan NIK tertentu
**When** Perangkat Desa memasukkan NIK tersebut pada pencarian
**Then** sistem menampilkan data penduduk yang sesuai dalam waktu ≤ **3.0 detik**

### Scenario 2: Data Tidak Ditemukan

**Given** tidak terdapat data penduduk dengan kata kunci yang dimasukkan
**When** Perangkat Desa menjalankan pencarian
**Then** sistem menampilkan hasil kosong dalam waktu ≤ **3.0 detik**

---

## US-PDD-03 - Mengubah Data Penduduk

**Usulan Metode Uji**: Integration Test / UAT

### Scenario 1: Update Data Valid

**Given** data penduduk telah tersimpan
**When** Perangkat Desa mengubah field yang diperbolehkan dengan data valid
**Then** sistem memperbarui database dan menampilkan data terbaru dalam waktu ≤ **3.0 detik**

### Scenario 2: Update dengan Data Tidak Valid

**Given** Perangkat Desa berada pada form edit penduduk
**When** Perangkat Desa memasukkan data dengan format tidak valid
**Then** sistem menolak perubahan dan menampilkan validasi dalam waktu ≤ **3.0 detik**

---

## US-PDD-04 - Mencatat Peristiwa Kelahiran

**Usulan Metode Uji**: Integration Test / UAT

### Scenario 1: Pencatatan Kelahiran Valid

**Given** Perangkat Desa telah login dan data penduduk tersedia
**When** Perangkat Desa memasukkan data kelahiran dengan seluruh field wajib valid
**Then** sistem menyimpan data kelahiran dan memperbarui data terkait dalam waktu ≤ **3.0 detik**

### Scenario 2: Data Kelahiran Tidak Lengkap

**Given** form kelahiran tersedia
**When** Perangkat Desa mengirim data tanpa field wajib
**Then** sistem menolak penyimpanan dan menampilkan validasi dalam waktu ≤ **3.0 detik**

---

## US-PDD-05 - Mencatat Peristiwa Kematian

**Usulan Metode Uji**: Integration Test / UAT

### Scenario 1: Pencatatan Kematian Valid

**Given** data penduduk yang akan dicatat sebagai meninggal tersedia
**When** Perangkat Desa memasukkan data kematian dengan data wajib valid
**Then** sistem menyimpan data kematian dan memperbarui status penduduk dalam waktu ≤ **3.0 detik**

### Scenario 2: Penduduk Tidak Ditemukan

**Given** NIK yang dimasukkan tidak terdapat pada database
**When** Perangkat Desa menyimpan data kematian
**Then** sistem menolak transaksi dan menampilkan pesan data penduduk tidak ditemukan dalam waktu ≤ **3.0 detik**

---

## US-PDD-06 - Mencatat Perpindahan Penduduk

**Usulan Metode Uji**: Integration Test / UAT

### Scenario 1: Pencatatan Perpindahan Valid

**Given** data penduduk tersedia dan data tujuan perpindahan valid
**When** Perangkat Desa menyimpan data perpindahan
**Then** sistem memperbarui status/alamat penduduk dan menyimpan riwayat perpindahan dalam waktu ≤ **3.0 detik**

### Scenario 2: Data Tujuan Tidak Lengkap

**Given** Perangkat Desa berada pada form perpindahan
**When** data tujuan wajib tidak diisi
**Then** sistem menolak penyimpanan dan menampilkan validasi dalam waktu ≤ **3.0 detik**

---

# EPIK 6 — PEMBUATAN & PENCETAKAN SURAT KETERANGAN

## US-SKL-01 - Membuat Surat Keterangan Lahir

**Usulan Metode Uji**: End-to-End System Test / UAT

### Scenario 1: Generate Surat Keterangan Lahir

**Given** data penduduk dan data kelahiran tersedia
**When** Perangkat Desa memilih data dan membuat Surat Keterangan Lahir
**Then** sistem menghasilkan surat berdasarkan data tersimpan dan menampilkan preview dalam waktu ≤ **3.0 detik**

### Scenario 2: Data Pendukung Tidak Lengkap

**Given** terdapat data kelahiran tanpa field wajib
**When** pengguna mencoba membuat surat
**Then** sistem menolak generate dan menampilkan field data yang harus dilengkapi dalam waktu ≤ **3.0 detik**

---

## US-SKM-01 - Membuat Surat Keterangan Meninggal

**Usulan Metode Uji**: End-to-End System Test / UAT

### Scenario 1: Generate Surat Keterangan Meninggal

**Given** data penduduk dan data kematian telah tersedia
**When** Perangkat Desa memilih data tersebut dan membuat surat
**Then** sistem menghasilkan surat dan preview dalam waktu ≤ **3.0 detik**

### Scenario 2: Data Kematian Tidak Tersedia

**Given** penduduk belum memiliki data kematian
**When** Perangkat Desa mencoba membuat Surat Keterangan Meninggal
**Then** sistem menolak pembuatan surat dan menampilkan pesan validasi dalam waktu ≤ **3.0 detik**

---

## US-SKP-01 - Membuat Surat Keterangan Pindah

**Usulan Metode Uji**: End-to-End System Test / UAT

### Scenario 1: Generate Surat Keterangan Pindah

**Given** data penduduk dan data perpindahan telah tersedia
**When** Perangkat Desa membuat Surat Keterangan Pindah
**Then** sistem menghasilkan surat berdasarkan data perpindahan dalam waktu ≤ **3.0 detik**

### Scenario 2: Data Perpindahan Tidak Lengkap

**Given** data perpindahan belum memiliki informasi tujuan wajib
**When** pengguna mencoba membuat surat
**Then** sistem menolak pembuatan surat dalam waktu ≤ **3.0 detik**

---

## US-SKD-01 - Membuat Surat Keterangan Domisili

**Usulan Metode Uji**: End-to-End System Test / UAT

### Scenario 1: Generate SKD

**Given** data penduduk memiliki NIK dan alamat yang valid
**When** Perangkat Desa memilih penduduk dan membuat SKD
**Then** sistem menghasilkan dokumen SKD berdasarkan data penduduk dan menampilkan preview dalam waktu ≤ **3.0 detik**

### Scenario 2: Data Penduduk Tidak Valid

**Given** data penduduk tidak memiliki alamat atau NIK yang valid
**When** Perangkat Desa membuat SKD
**Then** sistem menolak generate dan menampilkan validasi dalam waktu ≤ **3.0 detik**

---

## US-SRT-05 - Mencetak Surat Keterangan

**Usulan Metode Uji**: End-to-End System Test / User Acceptance Test (UAT)

### Scenario 1: Preview dan Cetak Surat

**Given** dokumen surat telah berhasil dibuat dan seluruh data wajib valid
**When** pengguna membuka preview dan memilih tombol Cetak
**Then** sistem menampilkan dokumen siap cetak dalam waktu ≤ **3.0 detik**

### Scenario 2: Surat Belum Lengkap

**Given** dokumen surat memiliki data wajib yang belum lengkap
**When** pengguna mencoba mencetak surat
**Then** sistem menolak proses cetak dan menampilkan informasi data yang harus dilengkapi dalam waktu ≤ **3.0 detik**

---

# EPIK 7 — DASHBOARD ADMINISTRASI

## US-DASH-01 - Melihat Dashboard Administrasi

**Usulan Metode Uji**: End-to-End System Test / UAT

### Scenario 1: Dashboard Menampilkan Ringkasan Data

**Given** pengguna telah login dan memiliki hak akses dashboard
**When** pengguna membuka halaman Dashboard
**Then** sistem menampilkan ringkasan jumlah surat, arsip, dan data administrasi yang tersedia dalam waktu ≤ **3.0 detik**

### Scenario 2: Pengguna Tidak Memiliki Hak Akses

**Given** pengguna telah login tetapi role tidak memiliki akses terhadap dashboard tertentu
**When** pengguna membuka halaman tersebut
**Then** sistem menolak akses dan tidak menampilkan data yang tidak diizinkan dalam waktu ≤ **3.0 detik**

---

# EPIK 8 — LAPORAN ADMINISTRASI

## US-LAP-01 - Melihat Laporan Arsip Surat

**Usulan Metode Uji**: Integration Test / UAT

### Scenario 1: Menampilkan Laporan Arsip

**Given** database memiliki data surat masuk
**When** Pimpinan atau pengguna berwenang membuka laporan arsip
**Then** sistem menampilkan data laporan berdasarkan periode/kriteria yang dipilih dalam waktu ≤ **3.0 detik**

### Scenario 2: Periode Tanpa Data

**Given** tidak terdapat arsip pada periode yang dipilih
**When** pengguna menjalankan laporan
**Then** sistem menampilkan laporan kosong atau informasi "data tidak ditemukan" dalam waktu ≤ **3.0 detik**

---

## US-LAP-02 - Melihat Laporan Data Kependudukan

**Usulan Metode Uji**: Integration Test / UAT

### Scenario 1: Menampilkan Laporan Kependudukan

**Given** database memiliki data penduduk
**When** pengguna berwenang membuka laporan kependudukan
**Then** sistem menampilkan data sesuai periode/kriteria dalam waktu ≤ **3.0 detik**

### Scenario 2: Filter Tidak Menghasilkan Data

**Given** filter periode atau kriteria tidak memiliki data yang sesuai
**When** pengguna menjalankan laporan
**Then** sistem menampilkan hasil kosong dalam waktu ≤ **3.0 detik**

---

## US-LAP-03 - Melihat Rekap Aktivitas Administrasi

**Usulan Metode Uji**: Integration Test / UAT

### Scenario 1: Menampilkan Rekap Aktivitas

**Given** sistem memiliki data aktivitas administrasi pengguna
**When** Pimpinan membuka rekap aktivitas
**Then** sistem menampilkan aktivitas yang tercatat berdasarkan pengguna/periode dalam waktu ≤ **3.0 detik**

### Scenario 2: Filter Aktivitas Tidak Ditemukan

**Given** tidak terdapat aktivitas sesuai filter yang dipilih
**When** Pimpinan menjalankan pencarian rekap
**Then** sistem menampilkan hasil kosong dalam waktu ≤ **3.0 detik**

---

# RINGKASAN ACCEPTANCE CRITERIA UTAMA

| ID              | Area Pengujian     | Acceptance Criteria                                                       |
| --------------- | ------------------ | ------------------------------------------------------------------------- |
| NFR-PE-01       | Latensi AI         | Pipeline AI sampai hasil/status tampil ≤ **5.0 detik**                    |
| AI-TIMEOUT      | Timeout            | > **10.0 detik** memicu fallback manual                                   |
| AI-TIMEOUT-MSG  | Pesan timeout      | Pesan timeout harus sama dengan teks yang ditentukan                      |
| AI-PIPELINE-01  | Preprocessing      | Tokenisasi → Stopword Removal → Stemming Nazief & Adriani                 |
| AI-PIPELINE-02  | Feature extraction | TF-IDF                                                                    |
| AI-PIPELINE-03  | Similarity         | Cosine Similarity                                                         |
| AI-PIPELINE-04  | Classification     | K-NN dengan **K=14**                                                      |
| AI-THRESHOLD-01 | Similarity rendah  | `< 0.35` → **Ambigu / Perlu Verifikasi Manual**                           |
| AI-THRESHOLD-02 | Similarity batas   | `= 0.35` + unik → **Rekomendasi AI Terbentuk**                            |
| AI-THRESHOLD-03 | Similarity imbang  | Skor tertinggi sama antar kategori → **Ambigu / Perlu Verifikasi Manual** |
| AI-OUTPUT-01    | Output valid       | Instansi / Lembaga / Masyarakat / Pribadi                                 |
| AI-ACC-01       | Akurasi model      | Akurasi K-NN K=14 **≥80%**                                                |
| NON-AI-PE-01    | CRUD/Pencarian     | Operasi selesai/tampil ≤ **3.0 detik**                                    |
| VER-01          | Human verification | Petugas dapat menyetujui atau mengoreksi kategori                         |
| VER-02          | Manual fallback    | Kategori manual dapat dipilih ketika AI gagal/ambigu                      |
| PDD-01          | NIK                | NIK tidak boleh duplikat                                                  |
| SURAT-01        | Surat              | Surat hanya dapat dibuat jika data wajib valid                            |
| AUTH-01         | Authentication     | Kredensial valid menghasilkan login sesuai role                           |
| AUTH-02         | RBAC               | Akses fitur dibatasi berdasarkan role                                     |

# Kriteria Kelulusan Sistem

Pengujian sistem dapat dinyatakan **memenuhi acceptance criteria** apabila seluruh kondisi berikut terpenuhi:

1. Seluruh User Story **US-AUTH-01 sampai US-LAP-03** memiliki skenario pengujian yang dapat dieksekusi.
2. Seluruh proses non-AI untuk CRUD, pencarian, penyimpanan, dan tampilan data memenuhi batas waktu **≤3.0 detik**.
3. Pipeline AI memenuhi batas latensi **≤5.0 detik** untuk proses normal.
4. Pipeline menggunakan urutan **Tokenisasi → Stopword Removal → Stemming Nazief & Adriani → TF-IDF → Cosine Similarity → K-NN K=14**.
5. Model menghasilkan akurasi pengujian **≥80%**.
6. Similarity tertinggi **<0.35** menghasilkan status **"Ambigu / Perlu Verifikasi Manual"**.
7. Similarity tertinggi **≥0.35 dan unik** menghasilkan status **"Rekomendasi AI Terbentuk"**.
8. Similarity tertinggi yang sama antar minimal dua kategori menghasilkan status **"Ambigu / Perlu Verifikasi Manual"**.
9. Output otomatis hanya menggunakan empat kategori: **Instansi, Lembaga, Masyarakat, Pribadi**.
10. Proses AI yang melebihi **10.0 detik** memicu fallback manual.
11. Pesan timeout ditampilkan persis sesuai spesifikasi.
12. Petugas dapat memilih kategori manual setelah fallback atau hasil ambigu.
13. Kategori yang telah diverifikasi dapat disimpan sebagai kategori final.
14. Sistem menerapkan pembatasan akses berdasarkan role **Administrator, Petugas Kesekretariatan, Perangkat Desa, dan Pimpinan**.
15. NIK dan nomor surat yang ditentukan sebagai unique key tidak boleh memiliki duplikasi.
16. Surat keterangan hanya dapat dibuat dan dicetak apabila seluruh data wajib telah tervalidasi.
