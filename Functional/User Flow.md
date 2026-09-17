

# DRAFT USER FLOW

## Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI

---

# 1. Langkah Alur Pengguna — Detailed Step-by-Step Flow

## A. Fitur Utama — Auto-Classification & Verifikasi Surat Masuk

### Alur Utama

**Entry Point → Input Surat → Validasi → Proses AI → Hasil → Verifikasi → Simpan**

| No. | Aktor   | Langkah                                             | Respons Sistem                                                 |
| --: | ------- | --------------------------------------------------- | -------------------------------------------------------------- |
|   1 | Petugas | Login ke sistem                                     | Sistem memvalidasi akun dan role                               |
|   2 | Petugas | Membuka menu **Surat Masuk**                        | Sistem menampilkan halaman pengelolaan surat                   |
|   3 | Petugas | Memilih **Tambah Surat**                            | Sistem menampilkan formulir input surat                        |
|   4 | Petugas | Mengisi informasi surat dan mengunggah dokumen/teks | Sistem menerima input                                          |
|   5 | Sistem  | Melakukan validasi awal                             | Sistem memeriksa format, ukuran, dan kelengkapan data          |
|   6 | Petugas | Memperbaiki data jika tidak valid                   | Sistem melakukan validasi ulang                                |
|   7 | Petugas | Menekan **Proses dengan AI**                        | Data dikirim untuk klasifikasi                                 |
|   8 | Sistem  | Menjalankan Tokenisasi                              | Teks dipecah menjadi token                                     |
|   9 | Sistem  | Menjalankan Stopword Removal                        | Stopword dihapus                                               |
|  10 | Sistem  | Menjalankan Stemming Nazief & Adriani               | Kata diubah menjadi bentuk dasar                               |
|  11 | Sistem  | Menghitung TF-IDF                                   | Sistem menghasilkan vektor TF-IDF                              |
|  12 | Sistem  | Menghitung Cosine Similarity                        | Sistem memperoleh nilai kemiripan                              |
|  13 | Sistem  | Menjalankan K-NN K=14                               | Sistem menentukan rekomendasi kategori                         |
|  14 | Sistem  | Mengevaluasi hasil                                  | Sistem menentukan apakah hasil valid/yakin atau ambigu         |
| 15A | Sistem  | Jika similarity ≥ 0,35 dan unik                     | Sistem menampilkan rekomendasi kategori                        |
| 15B | Sistem  | Jika similarity < 0,35 atau imbang                  | Sistem menampilkan status **Ambigu / Perlu Verifikasi Manual** |
|  16 | Petugas | Meninjau rekomendasi                                | Petugas melihat kategori dan informasi hasil                   |
| 17A | Petugas | Menyetujui rekomendasi                              | Sistem menggunakan rekomendasi sebagai kategori final          |
| 17B | Petugas | Tidak menyetujui/hasil ambigu                       | Petugas memilih kategori melalui dropdown                      |
|  18 | Sistem  | Menyimpan keputusan                                 | Kategori final tersimpan                                       |
|  19 | Sistem  | Mengubah status surat                               | Status menjadi **Terverifikasi**                               |
|  20 | Petugas | Membuka kembali arsip jika diperlukan               | Sistem menampilkan surat dan kategori final                    |

### Post-condition

Surat telah:

* tersimpan sebagai arsip digital;
* memiliki kategori final;
* memiliki status **Terverifikasi**;
* menggunakan hasil AI apabila disetujui petugas;
* atau menggunakan kategori hasil koreksi petugas apabila rekomendasi AI tidak sesuai.

---

# B. Fitur Pendukung — Pengelolaan & Pencetakan Surat Keterangan

### Alur Utama

**Entry Point → Cari Data Penduduk → Pilih Jenis Surat → Validasi → Generate Surat → Preview → Cetak**

| No. | Aktor          | Langkah                                     | Respons Sistem                                  |
| --: | -------------- | ------------------------------------------- | ----------------------------------------------- |
|   1 | Perangkat Desa | Login ke sistem                             | Sistem memvalidasi akun dan role                |
|   2 | Perangkat Desa | Membuka menu **Data Kependudukan**          | Sistem menampilkan data penduduk                |
|   3 | Perangkat Desa | Mencari data warga berdasarkan kriteria/NIK | Sistem menampilkan data yang sesuai             |
|   4 | Perangkat Desa | Memilih data penduduk                       | Sistem menampilkan detail data                  |
|   5 | Perangkat Desa | Membuka menu **Surat Keterangan**           | Sistem menampilkan jenis surat                  |
|   6 | Perangkat Desa | Memilih **Surat Keterangan Domisili (SKD)** | Sistem menampilkan formulir surat               |
|   7 | Sistem         | Mengambil data penduduk                     | Data digunakan untuk pengisian surat            |
|   8 | Perangkat Desa | Melengkapi data yang diperlukan             | Sistem menerima data                            |
|   9 | Sistem         | Memvalidasi kelengkapan data                | Sistem memastikan data yang diperlukan tersedia |
| 10A | Sistem         | Data valid                                  | Sistem membuat dokumen SKD                      |
| 10B | Sistem         | Data tidak lengkap                          | Sistem meminta Perangkat Desa melengkapi data   |
|  11 | Perangkat Desa | Melihat hasil surat                         | Sistem menampilkan dokumen siap cetak           |
|  12 | Perangkat Desa | Memilih **Cetak**                           | Sistem menyiapkan dokumen untuk pencetakan      |
|  13 | Perangkat Desa | Menjalankan proses cetak                    | Surat dicetak                                   |
|  14 | Sistem         | Menyelesaikan proses                        | Surat selesai dibuat/dicetak                    |

### Post-condition

Surat keterangan domisili telah dibuat berdasarkan data penduduk yang tersedia dan siap digunakan untuk kebutuhan administrasi.

> Alur yang sama dapat diterapkan pada **SKL, SKM, dan SKP**, dengan jenis surat dan data pendukung yang disesuaikan.

---

# 2. Spesifikasi 4 Status Sistem UI/UX

## A. State 1 — Validasi Awal / Client-Side Validation

### Kondisi

Pengguna baru selesai mengisi formulir atau memilih dokumen sebelum data dikirim ke server.

### Respons UI

**Jika valid:**

> ✓ Data siap diproses

Tombol:

**[Proses dengan AI]**

**Jika invalid:**

> ⚠️ Periksa kembali data sebelum melanjutkan.

Contoh pesan:

* `File harus berformat PDF.`
* `Ukuran file melebihi batas yang diperbolehkan.`
* `Teks surat belum diisi.`
* `Nomor surat belum diisi.`
* `Data wajib belum lengkap.`

### Prinsip UX

Kesalahan ditampilkan **dekat dengan field yang bermasalah**, sehingga pengguna tidak perlu menebak bagian mana yang harus diperbaiki.

---

# B. State 2 — Processing State / Skeleton UI

Ketika Petugas memilih **Proses dengan AI**, sistem masuk ke status pemrosesan.

### Tampilan

```text
┌──────────────────────────────────────┐
│       Menganalisis Surat...          │
│                                      │
│        [ Loading Indicator ]         │
│                                      │
│  ✓ Membaca teks surat                │
│  ✓ Memproses teks                    │
│  ● Menganalisis kemiripan            │
│  ○ Menentukan kategori               │
│                                      │
│       Mohon tunggu sebentar          │
└──────────────────────────────────────┘
```

### Target Waktu

**≤ 5,0 detik**

Pengukuran dimulai sejak data dikirim untuk klasifikasi hingga rekomendasi ditampilkan.

### Prinsip UX

Jangan hanya menampilkan:

> "Loading..."

Lebih baik memberikan informasi proses agar pengguna memahami bahwa sistem sedang bekerja.

---

# C. State 3 — Result Handling State

Terdapat dua kemungkinan hasil.

## C1. High Confidence / Hasil Yakin

### Kondisi

* Cosine Similarity tertinggi **≥ 0,35**
* Tidak terdapat nilai similarity yang imbang antar kategori.

### Tampilan

```text
┌──────────────────────────────────────┐
│ ✓ Rekomendasi AI                     │
│                                      │
│ Kategori: INSTANSI                   │
│                                      │
│ Cosine Similarity: 0,72              │
│                                      │
│ Hasil dapat ditinjau sebelum         │
│ ditetapkan sebagai kategori final.   │
│                                      │
│ [✓ Setujui & Simpan]  [Koreksi]     │
└──────────────────────────────────────┘
```

### Tindakan Petugas

**Setujui & Simpan**

→ kategori `Instansi` menjadi kategori final.

**Koreksi**

→ Petugas memilih kategori lain.

---

## C2. Ambiguous / Hasil Meragukan

### Kondisi

Salah satu:

* Cosine Similarity tertinggi **< 0,35**; atau
* terdapat similarity yang sama/imbang antara dua kategori berbeda.

### Tampilan

```text
┌──────────────────────────────────────┐
│ ⚠ Ambigu / Perlu Verifikasi Manual  │
│                                      │
│ Rekomendasi AI: Instansi             │
│                                      │
│ Sistem menemukan hasil yang          │
│ kurang meyakinkan.                   │
│                                      │
│ Kategori Final:                      │
│ [ Pilih Kategori ▼ ]                 │
│                                      │
│ [ Simpan Kategori Final ]            │
└──────────────────────────────────────┘
```

Dropdown:

```text
[ Pilih Kategori ▼ ]

○ Instansi
○ Lembaga
○ Masyarakat
○ Pribadi
```

Dengan demikian, AI **tidak memaksa keputusan otomatis** ketika hasilnya meragukan.

---

# D. State 4 — Fallback Mechanism

### Kondisi

Fallback aktif apabila:

* proses AI melebihi **10,0 detik**; atau
* terjadi error server/network.

### Tampilan

```text
┌──────────────────────────────────────┐
│ ⚠ AI Tidak Dapat Menyelesaikan       │
│    Analisis                          │
│                                      │
│ Proses otomatis melebihi batas      │
│ waktu atau terjadi gangguan sistem. │
│                                      │
│ Anda tetap dapat menentukan          │
│ kategori secara manual.              │
│                                      │
│ Kategori:                            │
│ [ Pilih Kategori ▼ ]                 │
│                                      │
│ [ Simpan Secara Manual ]             │
└──────────────────────────────────────┘
```

### Prinsip UX

**Jangan membuat pengguna mengulang seluruh proses.**

Data surat yang sudah dimasukkan tetap dipertahankan sehingga pengguna hanya perlu menentukan kategori secara manual.

---

# 3. Diagram Alur Sistem

## Mermaid Flowchart

```mermaid
graph TD
    A([Entry Point]) --> B[Login]
    B --> C[Buka Menu Surat Masuk]
    C --> D[Input Data / Upload Surat]
    D --> E{Validasi Client-Side}

    E -->|Invalid| F[Tampilkan Pesan Kesalahan]
    F --> D

    E -->|Valid| G[Kirim Data untuk Klasifikasi AI]
    G --> H[Processing State]

    H --> I[Tokenisasi]
    I --> J[Stopword Removal]
    J --> K[Stemming Nazief & Adriani]
    K --> L[TF-IDF]
    L --> M[Cosine Similarity]
    M --> N[K-NN K=14]
    N --> O{Evaluasi Hasil}

    O -->|Similarity >= 0.35 dan Unik| P[High Confidence]
    O -->|Similarity < 0.35 atau Imbang| Q[Ambigu / Perlu Verifikasi Manual]

    P --> R[Tampilkan Rekomendasi]
    R --> S{Keputusan Petugas}

    S -->|Setujui| T[Simpan Kategori AI]
    S -->|Koreksi| U[Pilih Kategori Manual]

    Q --> V[Tampilkan Warning + Rekomendasi]
    V --> U

    U --> W[Simpan Kategori Hasil Koreksi]

    T --> X[Status Terverifikasi]
    W --> X

    H --> Y{Processing > 10 detik / Error?}
    Y -->|Ya| Z[Fallback Manual]
    Y -->|Tidak| O

    Z --> AA[Pilih Kategori Manual]
    AA --> AB[Simpan Secara Manual]
    AB --> X

    X --> AC[(Arsip Digital)]
    AC --> AD([Completion])
```

### Struktur Logika

```text
INPUT SURAT
     │
     ▼
VALIDASI
 ┌───┴────┐
Invalid  Valid
  │        │
  ▼        ▼
Perbaiki  AI PROCESSING
           │
           ▼
      PREPROCESSING
           │
           ▼
         TF-IDF
           │
           ▼
   COSINE SIMILARITY
           │
           ▼
       K-NN K=14
           │
      ┌────┴─────┐
      ▼          ▼
   Yakin       Ambigu
      │          │
      ▼          ▼
 Rekomendasi   Warning
      │          │
      └────┬─────┘
           ▼
   VERIFIKASI PETUGAS
           │
      ┌────┴────┐
      ▼         ▼
   Setuju     Koreksi
      │         │
      └────┬────┘
           ▼
    KATEGORI FINAL
           │
           ▼
      ARSIP DIGITAL
```

**Cabang khusus:** jika proses AI mencapai **>10 detik** atau mengalami error, alur berpindah ke **Fallback Manual**, sehingga surat tetap dapat diselesaikan tanpa menunggu AI.

---

# 4. Tabel Kaitan Alur ke Use Case & Requirements

## A. Auto-Classification & Verifikasi

| Tahap Alur        | Use Case / User Story | Trigger / Kondisi Input             | System Response / Output            | Status UI State       |
| ----------------- | --------------------- | ----------------------------------- | ----------------------------------- | --------------------- |
| Login             | UC-AI-01              | Petugas memasukkan kredensial valid | Petugas masuk ke sistem             | Normal                |
| Input surat       | US-AI-01              | Petugas memasukkan/mengunggah surat | Data diterima                       | Input                 |
| Validasi          | US-AI-01              | Data/file belum memenuhi ketentuan  | Pesan kesalahan ditampilkan         | **Validation**        |
| Pengiriman        | US-AI-01              | Input valid                         | Data dikirim ke AI                  | Processing            |
| Tokenisasi        | US-AI-02              | Teks tersedia                       | Token dihasilkan                    | **Processing**        |
| Stopword Removal  | US-AI-02              | Token tersedia                      | Stopword dihilangkan                | **Processing**        |
| Stemming          | US-AI-02              | Token hasil filtering tersedia      | Kata dasar dihasilkan               | **Processing**        |
| TF-IDF            | US-AI-03              | Teks hasil preprocessing tersedia   | Vektor TF-IDF                       | **Processing**        |
| Cosine Similarity | US-AI-04              | Vektor tersedia                     | Nilai similarity                    | **Processing**        |
| K-NN              | US-AI-05              | Similarity tersedia                 | Prediksi kategori K=14              | **Processing**        |
| Hasil yakin       | US-AI-06/07           | Similarity ≥0,35 dan unik           | Rekomendasi kategori ditampilkan    | **High Confidence**   |
| Hasil ambigu      | US-VER-01             | Similarity <0,35 atau imbang        | Warning dan rekomendasi ditampilkan | **Ambiguous**         |
| Persetujuan       | US-VER-01/03          | Petugas menyetujui rekomendasi      | Kategori AI menjadi kategori final  | Result                |
| Koreksi           | US-VER-02             | Petugas tidak menyetujui            | Dropdown kategori ditampilkan       | **Manual Correction** |
| Simpan            | US-VER-03             | Petugas menentukan kategori         | Kategori final tersimpan            | Completion            |
| Timeout/Error     | UC-AI-01              | AI >10 detik/error                  | Sistem beralih ke input manual      | **Fallback**          |
| Manual fallback   | US-VER-02/03          | AI tidak tersedia                   | Petugas memilih kategori            | **Fallback**          |
| Selesai           | US-VER-03             | Kategori final tersedia             | Status menjadi Terverifikasi        | **Completion**        |

---

## B. Pengelolaan & Pencetakan Surat Keterangan

| Tahap Alur    | Use Case / User Story | Trigger / Kondisi Input    | System Response / Output                  | Status UI State |
| ------------- | --------------------- | -------------------------- | ----------------------------------------- | --------------- |
| Login         | US-SKD-01             | Perangkat Desa login       | Sistem memvalidasi role                   | Normal          |
| Data penduduk | US-PDD-01             | Membuka data kependudukan  | Data penduduk ditampilkan                 | Normal          |
| Pencarian     | US-PDD-02             | NIK/kriteria dimasukkan    | Data warga ditampilkan                    | Search          |
| Pilih warga   | US-SKD-01             | Data penduduk ditemukan    | Detail penduduk ditampilkan               | Selection       |
| Pilih SKD     | US-SKD-01             | Perangkat Desa memilih SKD | Form surat ditampilkan                    | Input           |
| Pengisian     | US-SKD-01             | Data surat dilengkapi      | Sistem menerima data                      | Input           |
| Validasi      | US-SKD-01             | Data belum lengkap         | Sistem meminta perbaikan                  | **Validation**  |
| Generate      | US-SKD-01             | Data valid                 | Dokumen SKD dibuat                        | Processing      |
| Preview       | US-SRT-05             | Dokumen berhasil dibuat    | Surat siap ditinjau                       | Result          |
| Cetak         | US-SRT-05             | Pengguna memilih Cetak     | Dokumen dikirim ke proses pencetakan      | Completion      |
| Selesai       | US-SRT-05             | Proses cetak selesai       | Surat tersedia sebagai hasil administrasi | **Completion**  |

---

# 5. Prinsip UX yang Digunakan

### 1. AI sebagai Assistant, Bukan Decision Maker

Alur selalu memberikan kesempatan kepada Petugas untuk:

**AI Recommendation → Review → Approve / Correct → Final**

Bukan:

**AI → Otomatis Final**

### 2. Tidak Ada Dead End

Setiap kondisi memiliki jalan keluar:

* Input salah → **Perbaiki**
* AI yakin → **Setujui/Koreksi**
* AI ambigu → **Verifikasi Manual**
* AI timeout/error → **Fallback Manual**

### 3. Transparansi AI

Pengguna minimal mengetahui:

* kategori rekomendasi;
* status yakin/ambigu;
* nilai Cosine Similarity;
* alasan perlunya verifikasi ketika threshold tidak terpenuhi.

### 4. Jangan Kehilangan Data

Pada kondisi timeout atau error, data surat yang sudah dimasukkan **tetap dipertahankan** sehingga Petugas dapat melanjutkan secara manual.

### 5. Target Waktu yang Jelas

| Kondisi                               | Respons Sistem                   |
| ------------------------------------- | -------------------------------- |
| AI selesai **≤5,0 detik**             | Tampilkan hasil                  |
| AI masih berjalan sampai **10 detik** | Tetap tampilkan processing state |
| AI **>10 detik**                      | Aktifkan fallback manual         |
| AI mengalami error                    | Aktifkan fallback manual         |


