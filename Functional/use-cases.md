	# USE CASE DETAIL

## UC-AI-01 — Mengklasifikasikan dan Memverifikasi Surat Masuk Berbasis AI

| Atribut             | Detail                                                       |
| ------------------- | ------------------------------------------------------------ |
| **ID Use Case**     | UC-AI-01                                                     |
| **Nama Use Case**   | Mengklasifikasikan dan Memverifikasi Surat Masuk Berbasis AI |
| **Aktor Utama**     | Petugas Kesekretariatan / Tata Usaha                         |
| **Aktor Pendukung** | Sistem AI Engine                                             |
| **Prioritas**       | Must Have                                                    |
| **Traceability**    | US-AI-01 s.d. US-AI-07, US-VER-01 s.d. US-VER-03             |
| **Input Utama**     | Dokumen/teks surat masuk                                     |
| **Output Utama**    | Rekomendasi kategori dan kategori final terverifikasi        |

---

## 1. Pre-kondisi

1. Petugas Kesekretariatan telah login dengan hak akses yang valid.
2. Dataset latih terlabel minimal **50 data** telah tersedia.
3. Dataset digunakan sebagai basis klasifikasi K-NN.
4. Parameter K-NN telah ditetapkan sebesar **K=14**.
5. Surat yang akan diproses memiliki teks yang dapat digunakan untuk klasifikasi.

---

## 2. Post-kondisi

1. Data surat tersimpan sebagai arsip digital.
2. Surat memiliki status **"Terverifikasi"** setelah keputusan Petugas.
3. Surat memiliki salah satu kategori final:

   * Instansi
   * Lembaga
   * Masyarakat
   * Pribadi
4. Apabila hasil AI dianggap tidak sesuai atau ambigu, kategori final merupakan hasil koreksi Petugas.

---

## 3. Skenario Utama — Happy Flow

| No. | Aktor   | Aktivitas                                                                                        |
| --: | ------- | ------------------------------------------------------------------------------------------------ |
|   1 | Petugas | Membuka fitur pengelolaan surat masuk.                                                           |
|   2 | Petugas | Memasukkan/mengunggah dokumen atau teks surat masuk.                                             |
|   3 | Sistem  | Menerima teks surat sebagai input klasifikasi.                                                   |
|   4 | Sistem  | Melakukan **Tokenisasi** terhadap teks surat.                                                    |
|   5 | Sistem  | Melakukan **Stopword Removal** terhadap token hasil tokenisasi.                                  |
|   6 | Sistem  | Melakukan **Stemming menggunakan Nazief & Adriani**.                                             |
|   7 | Sistem  | Menghasilkan bobot **TF-IDF** dari teks hasil preprocessing.                                     |
|   8 | Sistem  | Menghitung **Cosine Similarity** antara dokumen input dan data latih.                            |
|   9 | Sistem  | Menentukan tetangga terdekat menggunakan **K-NN dengan K=14**.                                   |
|  10 | Sistem  | Menentukan rekomendasi kategori berdasarkan hasil klasifikasi.                                   |
|  11 | Sistem  | Menampilkan salah satu rekomendasi kategori: **Instansi, Lembaga, Masyarakat, atau Pribadi**.    |
|  12 | Sistem  | Menampilkan rekomendasi dalam waktu pemrosesan **≤ 5,0 detik** sejak proses klasifikasi dikirim. |
|  13 | Petugas | Meninjau rekomendasi kategori AI.                                                                |
|  14 | Petugas | Menyetujui hasil klasifikasi.                                                                    |
|  15 | Sistem  | Menyimpan kategori sebagai kategori final dan mengubah status surat menjadi **"Terverifikasi"**. |

---

## 4. Skenario Alternatif — Koreksi Manual

Skenario ini digunakan ketika hasil klasifikasi AI tidak dapat langsung dijadikan kategori final.

| No. | Aktor   | Aktivitas                                                                                                                                 |
| --: | ------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
|   1 | Petugas | Mengunggah atau memasukkan teks surat.                                                                                                    |
|   2 | Sistem  | Menjalankan preprocessing: Tokenisasi, Stopword Removal, dan Stemming Nazief & Adriani.                                                   |
|   3 | Sistem  | Menghasilkan representasi TF-IDF.                                                                                                         |
|   4 | Sistem  | Menghitung Cosine Similarity terhadap data latih.                                                                                         |
|   5 | Sistem  | Menemukan bahwa skor Cosine Similarity tertinggi **< 0,35**, atau terdapat nilai similarity yang sama/imbang antara dua kategori berbeda. |
|   6 | Sistem  | Memberikan status **"Ambigu / Perlu Verifikasi Manual"**.                                                                                 |
|   7 | Sistem  | Menampilkan hasil rekomendasi kepada Petugas untuk ditinjau.                                                                              |
|   8 | Petugas | Memeriksa isi surat dan menentukan kategori yang benar.                                                                                   |
|   9 | Petugas | Melakukan override/koreksi kategori.                                                                                                      |
|  10 | Sistem  | Menyimpan kategori hasil koreksi sebagai kategori final.                                                                                  |
|  11 | Sistem  | Mengubah status surat menjadi **"Terverifikasi"**.                                                                                        |

---

## 5. Aturan Klasifikasi

Pipeline klasifikasi harus mengikuti urutan:

**Teks Surat**
↓
**Tokenisasi**
↓
**Stopword Removal**
↓
**Stemming Nazief & Adriani**
↓
**TF-IDF**
↓
**Cosine Similarity**
↓
**K-NN (K=14)**
↓
**Rekomendasi Kategori**
↓
**Verifikasi Petugas**
↓
**Kategori Final**

### Kategori Valid

Sistem hanya menghasilkan kategori:

1. **Instansi**
2. **Lembaga**
3. **Masyarakat**
4. **Pribadi**

### Aturan Ambiguitas

Hasil klasifikasi harus ditandai:

> **"Ambigu / Perlu Verifikasi Manual"**

apabila memenuhi salah satu kondisi:

* skor **Cosine Similarity tertinggi < 0,35**; atau
* terdapat nilai similarity yang **sama/imbang antara dua kategori berbeda**.

---

## 6. Acceptance Criteria — BDD/Gherkin

### Skenario 1 — Klasifikasi Berhasil dan Disetujui Petugas

```gherkin
Feature: Klasifikasi dan Verifikasi Surat Masuk Berbasis AI

Scenario: Surat instansi berhasil diklasifikasikan dan diverifikasi
  Given Petugas Kesekretariatan telah login dengan hak akses yang valid
  And tersedia minimal 50 data latih surat terlabel
  And parameter K-NN adalah K=14
  And Petugas mengunggah surat yang termasuk kategori Instansi
  When Petugas menjalankan proses klasifikasi AI
  Then sistem melakukan Tokenisasi
  And sistem melakukan Stopword Removal
  And sistem melakukan Stemming Nazief & Adriani
  And sistem menghitung bobot TF-IDF
  And sistem menghitung Cosine Similarity
  And sistem melakukan klasifikasi menggunakan K-NN dengan K=14
  And sistem menghasilkan rekomendasi kategori "Instansi"
  And waktu pemrosesan sejak klasifikasi dikirim hingga rekomendasi ditampilkan tidak lebih dari 5.0 detik
  And Petugas menyetujui rekomendasi "Instansi"
  Then sistem menyimpan "Instansi" sebagai kategori final
  And status surat menjadi "Terverifikasi"
```

### Skenario 2 — Hasil Ambigu dan Dikoreksi Manual

```gherkin
Scenario: Surat ambigu ditandai dan dikoreksi oleh Petugas
  Given Petugas Kesekretariatan telah login dengan hak akses yang valid
  And tersedia minimal 50 data latih surat terlabel
  And parameter K-NN adalah K=14
  And Petugas mengunggah surat dengan istilah yang ambigu atau tumpang tindih antar kategori
  When sistem menjalankan preprocessing Tokenisasi, Stopword Removal, dan Stemming Nazief & Adriani
  And sistem menghitung TF-IDF dan Cosine Similarity
  And skor Cosine Similarity tertinggi yang diperoleh adalah kurang dari 0.35
  Then sistem memberikan status "Ambigu / Perlu Verifikasi Manual"
  And sistem menampilkan rekomendasi klasifikasi kepada Petugas
  When Petugas memeriksa isi surat
  And Petugas mengubah kategori menjadi "Lembaga"
  Then sistem menyimpan "Lembaga" sebagai kategori final
  And status surat menjadi "Terverifikasi"
```

---

## 7. Skenario Tambahan — Similarity Imbang

```gherkin
Scenario: Dua kategori memiliki nilai similarity yang sama
  Given Petugas Kesekretariatan telah login
  And tersedia dataset latih terlabel
  And parameter K-NN adalah K=14
  When Petugas menjalankan klasifikasi terhadap surat masuk
  And terdapat nilai Cosine Similarity yang sama antara dua kategori berbeda
  Then sistem memberikan status "Ambigu / Perlu Verifikasi Manual"
  And sistem tidak menetapkan kategori final secara otomatis
  When Petugas memilih kategori yang sesuai
  Then sistem menyimpan kategori pilihan Petugas sebagai kategori final
  And status surat menjadi "Terverifikasi"
```

---

## 8. Kriteria Keberhasilan Use Case

Use Case **UC-AI-01** dinyatakan berhasil apabila:

* Pipeline preprocessing berjalan secara berurutan.
* TF-IDF berhasil menghasilkan representasi teks.
* Cosine Similarity berhasil dihitung.
* K-NN menggunakan **K=14**.
* Output klasifikasi hanya berupa salah satu dari **4 kategori valid**.
* Waktu pemrosesan klasifikasi **≤ 5,0 detik**.
* Hasil dengan similarity tertinggi **< 0,35** ditandai ambigu.
* Hasil similarity yang sama/imbang antar dua kategori ditandai ambigu.
* Petugas dapat melakukan verifikasi atau koreksi.
* Kategori final tersimpan setelah verifikasi.
* Status akhir surat menjadi **"Terverifikasi"**.

## 9. Traceability

| Use Case | User Story | Functional Requirement       | Non-Functional Requirement |
| -------- | ---------- | ---------------------------- | -------------------------- |
| UC-AI-01 | US-AI-01   | FR-AI-01                     | —                          |
| UC-AI-01 | US-AI-02   | FR-AI-02, FR-AI-03, FR-AI-04 | —                          |
| UC-AI-01 | US-AI-03   | FR-AI-05                     | —                          |
| UC-AI-01 | US-AI-04   | FR-AI-06                     | —                          |
| UC-AI-01 | US-AI-05   | FR-AI-07                     | NFR-FS-01, NFR-PE-01       |
| UC-AI-01 | US-AI-06   | FR-AI-08                     | NFR-FS-01                  |
| UC-AI-01 | US-AI-07   | FR-AI-09                     | NFR-PE-01                  |
| UC-AI-01 | US-VER-01  | FR-VER-01                    | NFR-FS-01                  |
| UC-AI-01 | US-VER-02  | FR-VER-02, FR-VER-03         | —                          |
| UC-AI-01 | US-VER-03  | FR-VER-04                    | —                          |
