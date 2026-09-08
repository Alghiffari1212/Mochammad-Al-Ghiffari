# SOFTWARE REQUIREMENTS SPECIFICATION (SRS)

## Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI

**Platform:** Website
**Stack:** PHP, MySQL, JavaScript
**Metode AI:** Text Mining + TF-IDF + Cosine Similarity + K-Nearest Neighbor (K-NN), K=14
**Prioritas:** MoSCoW
**Acuan Kualitas:** ISO/IEC 25010

---

# 1. Tujuan, Scope, dan Definisi Istilah

## 1.1 Tujuan Dokumen

Dokumen Software Requirements Specification (SRS) ini mendefinisikan kebutuhan fungsional, non-fungsional, kebutuhan data, serta aturan bisnis dari **Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI**.

Dokumen ini menjadi acuan untuk memastikan fungsi yang dikembangkan sesuai dengan kebutuhan yang telah ditentukan pada PRD dan dapat diverifikasi melalui pengujian, demonstrasi, inspeksi, atau analisis.

SRS ini tidak membahas detail implementasi kode, arsitektur sistem, DFD, ERD secara mendalam, maupun desain visual UI/UX.

## 1.2 Scope Sistem

Sistem mencakup:

1. Autentikasi dan manajemen pengguna.
2. Pengelolaan surat masuk.
3. Pencarian arsip digital.
4. Klasifikasi otomatis surat masuk menggunakan AI.
5. Verifikasi dan koreksi hasil klasifikasi oleh petugas.
6. Pengelolaan data kependudukan.
7. Pembuatan dan pencetakan surat keterangan.
8. Dashboard administrasi.
9. Laporan administrasi arsip dan kependudukan.

Klasifikasi AI menghasilkan empat kategori:

* **Instansi**
* **Lembaga**
* **Masyarakat**
* **Pribadi**

### Batasan Scope

Sistem tidak mencakup:

* AI real-time/streaming.
* Model AI kompleks berbasis GPU seperti CNN/LLM.
* Integrasi API eksternal nasional.
* Aplikasi mobile native.

---

## 1.3 Definisi Istilah

| Istilah               | Definisi                                                                                                                                 |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| **SRS**               | Software Requirements Specification, dokumen yang mendefinisikan kebutuhan sistem perangkat lunak.                                       |
| **PRD**               | Product Requirements Document, dokumen kebutuhan produk sebagai dasar penyusunan SRS.                                                    |
| **E-Arsip**           | Sistem pengelolaan arsip secara digital.                                                                                                 |
| **Preprocessing**     | Tahapan persiapan teks sebelum digunakan dalam proses klasifikasi.                                                                       |
| **Tokenisasi**        | Proses memecah teks menjadi token atau kata.                                                                                             |
| **Stopword Removal**  | Proses menghilangkan kata-kata yang dianggap kurang memiliki kontribusi terhadap proses klasifikasi.                                     |
| **Stemming**          | Proses mengubah kata menjadi bentuk dasarnya. Sistem menggunakan algoritma Nazief & Adriani.                                             |
| **TF-IDF**            | Term Frequency–Inverse Document Frequency, metode pembobotan kata berdasarkan tingkat kepentingannya dalam dokumen dan kumpulan dokumen. |
| **Cosine Similarity** | Metode untuk mengukur tingkat kemiripan antara dua vektor dokumen.                                                                       |
| **K-NN**              | K-Nearest Neighbor, metode klasifikasi berdasarkan kedekatan data terhadap sejumlah tetangga terdekat.                                   |
| **K=14**              | Jumlah tetangga terdekat yang digunakan dalam proses klasifikasi K-NN.                                                                   |
| **Data Latih**        | Data surat yang telah memiliki label kategori dan digunakan sebagai dasar klasifikasi.                                                   |
| **Data Uji**          | Data yang digunakan untuk mengevaluasi kemampuan klasifikasi model.                                                                      |
| **Verifikasi**        | Proses pemeriksaan hasil klasifikasi AI oleh petugas.                                                                                    |
| **Koreksi**           | Tindakan petugas mengubah hasil klasifikasi AI apabila hasil tersebut tidak sesuai.                                                      |
| **NIK**               | Nomor Induk Kependudukan sebagai identitas unik penduduk.                                                                                |
| **No. Surat**         | Nomor identifikasi surat administrasi.                                                                                                   |
| **SKL**               | Surat Keterangan Lahir/Kelahiran.                                                                                                        |
| **SKM**               | Surat Keterangan Meninggal/Kematian.                                                                                                     |
| **SKP**               | Surat Keterangan Pindah.                                                                                                                 |
| **SKD**               | Surat Keterangan Domisili.                                                                                                               |
| **MoSCoW**            | Metode prioritas kebutuhan yang terdiri dari Must Have, Should Have, Could Have, dan Won't Have.                                         |
| **Black-Box Testing** | Pengujian berdasarkan fungsi sistem tanpa melihat implementasi internal sistem.                                                          |
| **Usability**         | Tingkat kemudahan sistem untuk dipelajari, digunakan, dan diterima oleh pengguna.                                                        |

---

# 2. Deskripsi Umum Sistem

## 2.1 Gambaran Umum

Sistem merupakan aplikasi berbasis website yang mengintegrasikan pengelolaan arsip surat masuk dengan administrasi kependudukan.

Pada modul arsip, petugas dapat memasukkan surat dan memperoleh bantuan klasifikasi otomatis menggunakan metode Text Mining dan K-NN. Hasil klasifikasi tidak menjadi keputusan final secara otomatis karena petugas tetap dapat melakukan verifikasi dan koreksi.

Pada modul administrasi kependudukan, perangkat desa dapat mengelola data penduduk serta menghasilkan surat keterangan berdasarkan jenis layanan yang tersedia.

---

## 2.2 Target User dan Stakeholder

| Aktor                              | Kebutuhan Utama                     | Peran dalam Sistem                            |
| ---------------------------------- | ----------------------------------- | --------------------------------------------- |
| Petugas Kesekretariatan/Tata Usaha | Pengelolaan dan klasifikasi surat   | Mengelola arsip dan memverifikasi hasil AI    |
| Perangkat Desa/Admin Kelurahan     | Pengelolaan data penduduk dan surat | Mengelola data kependudukan dan membuat surat |
| Masyarakat/Warga                   | Pelayanan administrasi              | Penerima layanan administrasi                 |
| Pimpinan/Kepala Desa               | Supervisi dan laporan               | Memantau informasi administrasi               |
| Administrator/Tim IT               | Pengelolaan sistem                  | Mengelola pengguna dan operasional sistem     |

---

## 2.3 Lingkungan Operasi

Sistem dioperasikan dalam lingkungan:

| Komponen    | Spesifikasi                                            |
| ----------- | ------------------------------------------------------ |
| Platform    | Website                                                |
| Client      | Web Browser                                            |
| Server-side | PHP                                                    |
| Database    | MySQL                                                  |
| Client-side | JavaScript                                             |
| Input surat | PDF/scan/teks mentah sesuai data yang tersedia         |
| Pengguna    | Petugas, perangkat desa/admin, pimpinan, administrator |

---

## 2.4 Asumsi dan Dependensi Operasional

1. Pengguna memiliki akses ke browser untuk menggunakan sistem.
2. Sistem memiliki akses ke database MySQL.
3. Tersedia data surat yang dapat digunakan untuk proses klasifikasi.
4. Tersedia minimal **50–100 data surat terlabel** sebagai data latih awal.
5. Data surat memiliki informasi teks yang dapat diproses.
6. Pengguna memiliki hak akses sesuai dengan perannya.
7. Penggunaan sistem bergantung pada ketersediaan lingkungan website dan database.

---

# 3. Functional Requirements (FR)

## 3.1 Authentication dan Manajemen Pengguna

| ID         | Deskripsi Kebutuhan (Pola Mandatori)                                                                                                                              | Prioritas | Metode Verifikasi |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------- | ----------------- |
| FR-AUTH-01 | Sistem harus dapat memvalidasi kredensial pengguna saat pengguna melakukan login → pengguna berhasil masuk apabila kredensial valid.                              | Must Have | Test              |
| FR-AUTH-02 | Sistem harus dapat menolak akses pengguna saat kredensial login tidak valid → sistem menampilkan informasi kegagalan login.                                       | Must Have | Test              |
| FR-AUTH-03 | Sistem harus dapat memberikan akses berdasarkan role pengguna saat pengguna berhasil login → pengguna hanya dapat mengakses fungsi sesuai hak aksesnya.           | Must Have | Test              |
| FR-AUTH-04 | Sistem harus dapat mengelola data pengguna saat administrator melakukan pengelolaan akun → data pengguna tersimpan atau diperbarui sesuai tindakan administrator. | Must Have | Demo              |

---

## 3.2 Pengelolaan Surat Masuk

| ID        | Deskripsi Kebutuhan (Pola Mandatori)                                                                                                         | Prioritas  | Metode Verifikasi |
| --------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ----------------- |
| FR-SRT-01 | Sistem harus dapat mencatat data surat masuk saat petugas memasukkan data surat → data surat tersimpan dalam arsip digital.                  | Must Have  | Test              |
| FR-SRT-02 | Sistem harus dapat menyimpan dokumen surat saat petugas mengunggah dokumen → dokumen menjadi bagian dari arsip digital.                      | Must Have  | Test              |
| FR-SRT-03 | Sistem harus dapat menampilkan data surat saat petugas membuka arsip → informasi surat ditampilkan.                                          | Must Have  | Demo              |
| FR-SRT-04 | Sistem harus dapat mencari arsip surat saat petugas memasukkan kriteria pencarian → sistem menampilkan arsip yang sesuai.                    | Must Have  | Test              |
| FR-SRT-05 | Sistem harus dapat menampilkan hasil pencarian surat saat terdapat arsip yang sesuai → daftar arsip yang relevan ditampilkan.                | Must Have  | Test              |
| FR-SRT-06 | Sistem harus dapat menyaring arsip berdasarkan kategori saat petugas memilih kategori → sistem menampilkan surat pada kategori yang dipilih. | Could Have | Test              |

---

# 3.3 Pipeline AI Classification

| ID       | Deskripsi Kebutuhan (Pola Mandatori)                                                                                                                               | Prioritas | Metode Verifikasi |
| -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------- | ----------------- |
| FR-AI-01 | Sistem harus dapat menerima teks surat saat surat dimasukkan untuk proses klasifikasi → teks tersedia sebagai input klasifikasi.                                   | Must Have | Test              |
| FR-AI-02 | Sistem harus dapat melakukan tokenisasi terhadap teks saat proses preprocessing dijalankan → teks berubah menjadi token.                                           | Must Have | Analysis          |
| FR-AI-03 | Sistem harus dapat menghapus stopword saat preprocessing dijalankan → token yang termasuk stopword tidak digunakan pada tahap berikutnya.                          | Must Have | Analysis          |
| FR-AI-04 | Sistem harus dapat melakukan stemming Nazief & Adriani saat preprocessing dijalankan → token berubah menjadi bentuk dasar.                                         | Must Have | Analysis          |
| FR-AI-05 | Sistem harus dapat menghitung bobot TF-IDF saat teks hasil preprocessing tersedia → sistem menghasilkan representasi berbobot.                                     | Must Have | Analysis          |
| FR-AI-06 | Sistem harus dapat menghitung Cosine Similarity saat vektor teks dan data latih tersedia → sistem menghasilkan nilai kemiripan.                                    | Must Have | Analysis          |
| FR-AI-07 | Sistem harus dapat melakukan klasifikasi K-NN dengan K=14 saat nilai kemiripan tersedia → sistem menentukan kategori surat.                                        | Must Have | Test/Analysis     |
| FR-AI-08 | Sistem harus dapat menghasilkan kategori Instansi, Lembaga, Masyarakat, atau Pribadi saat proses klasifikasi selesai → sistem menampilkan label hasil klasifikasi. | Must Have | Test              |
| FR-AI-09 | Sistem harus dapat menampilkan hasil klasifikasi saat proses AI selesai → kategori hasil klasifikasi ditampilkan kepada petugas.                                   | Must Have | Demo              |
| FR-AI-10 | Sistem harus dapat menggunakan data surat terlabel saat proses klasifikasi dilakukan → sistem menggunakan data tersebut sebagai dasar klasifikasi.                 | Must Have | Analysis          |

---

# 3.4 Verifikasi dan Koreksi Manual

| ID        | Deskripsi Kebutuhan (Pola Mandatori)                                                                                                                        | Prioritas | Metode Verifikasi |
| --------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- | --------- | ----------------- |
| FR-VER-01 | Sistem harus dapat menampilkan hasil klasifikasi AI saat proses klasifikasi selesai → petugas dapat melihat kategori yang diberikan sistem.                 | Must Have | Demo              |
| FR-VER-02 | Sistem harus dapat menerima keputusan verifikasi petugas saat petugas memeriksa hasil klasifikasi → status hasil klasifikasi tercatat.                      | Must Have | Test              |
| FR-VER-03 | Sistem harus dapat mengubah kategori surat saat petugas menemukan hasil klasifikasi yang tidak sesuai → kategori surat diperbarui sesuai keputusan petugas. | Must Have | Test              |
| FR-VER-04 | Sistem harus dapat menyimpan hasil koreksi petugas saat petugas mengubah kategori → kategori hasil koreksi tersimpan pada arsip.                            | Must Have | Test              |

---

# 3.5 Pengelolaan Data Kependudukan

| ID        | Deskripsi Kebutuhan (Pola Mandatori)                                                                                                 | Prioritas | Metode Verifikasi |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------ | --------- | ----------------- |
| FR-PDD-01 | Sistem harus dapat mencatat data penduduk saat perangkat desa memasukkan data penduduk → data penduduk tersimpan secara terstruktur. | Must Have | Test              |
| FR-PDD-02 | Sistem harus dapat mencari data penduduk saat perangkat desa memasukkan kriteria pencarian → data penduduk yang sesuai ditampilkan.  | Must Have | Test              |
| FR-PDD-03 | Sistem harus dapat memperbarui data penduduk saat perangkat desa melakukan perubahan data → data penduduk diperbarui.                | Must Have | Test              |
| FR-PDD-04 | Sistem harus dapat mencatat data kelahiran saat perangkat desa memasukkan informasi kelahiran → data kelahiran tersimpan.            | Must Have | Test              |
| FR-PDD-05 | Sistem harus dapat mencatat data kematian saat perangkat desa memasukkan informasi kematian → data kematian tersimpan.               | Must Have | Test              |
| FR-PDD-06 | Sistem harus dapat mencatat data perpindahan saat perangkat desa memasukkan informasi perpindahan → data perpindahan tersimpan.      | Must Have | Test              |
| FR-PDD-07 | Sistem harus dapat memvalidasi keunikan NIK saat data penduduk disimpan → sistem menolak data apabila NIK telah digunakan.           | Must Have | Test              |
| FR-PDD-08 | Sistem harus dapat memvalidasi nomor surat saat data surat disimpan → sistem mencegah penggunaan nomor surat yang telah digunakan.   | Must Have | Test              |

---

# 3.6 Pembuatan dan Pencetakan Surat Keterangan

| ID        | Deskripsi Kebutuhan (Pola Mandatori)                                                                                                                                | Prioritas | Metode Verifikasi |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------- | ----------------- |
| FR-SKL-01 | Sistem harus dapat membuat Surat Keterangan Lahir saat perangkat desa memilih layanan kelahiran dan data penduduk tersedia → surat keterangan lahir terbentuk.      | Must Have | Test              |
| FR-SKM-01 | Sistem harus dapat membuat Surat Keterangan Kematian saat perangkat desa memilih layanan kematian dan data penduduk tersedia → surat keterangan kematian terbentuk. | Must Have | Test              |
| FR-SKP-01 | Sistem harus dapat membuat Surat Keterangan Pindah saat perangkat desa memilih layanan pindah dan data penduduk tersedia → surat keterangan pindah terbentuk.       | Must Have | Test              |
| FR-SKD-01 | Sistem harus dapat membuat Surat Keterangan Domisili saat perangkat desa memilih layanan domisili dan data penduduk tersedia → surat keterangan domisili terbentuk. | Must Have | Test              |
| FR-SRT-07 | Sistem harus dapat mencetak surat keterangan saat perangkat desa memilih perintah pencetakan → dokumen surat siap dicetak.                                          | Must Have | Demo              |

---

# 3.7 Dashboard dan Laporan

| ID         | Deskripsi Kebutuhan (Pola Mandatori)                                                                                                                                   | Prioritas   | Metode Verifikasi |
| ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------- | ----------------- |
| FR-DASH-01 | Sistem harus dapat menampilkan ringkasan administrasi saat pengguna dengan hak akses dashboard membuka halaman dashboard → informasi ringkas administrasi ditampilkan. | Should Have | Demo              |
| FR-LAP-01  | Sistem harus dapat menghasilkan laporan arsip saat pengguna yang memiliki hak akses memilih laporan arsip → laporan arsip ditampilkan.                                 | Should Have | Test              |
| FR-LAP-02  | Sistem harus dapat menghasilkan laporan kependudukan saat pengguna yang memiliki hak akses memilih laporan kependudukan → laporan data kependudukan ditampilkan.       | Should Have | Test              |
| FR-LAP-03  | Sistem harus dapat menampilkan rekap aktivitas administrasi saat pimpinan membuka laporan → informasi rekap administrasi ditampilkan.                                  | Should Have | Demo              |
| FR-HIS-01  | Sistem harus dapat menampilkan riwayat perubahan data saat pengguna berwenang meminta riwayat → perubahan data yang tercatat ditampilkan.                              | Could Have  | Test              |

---

# 4. Non-Functional Requirements (NFR)

> **Catatan:** Target numerik yang tidak diberikan secara eksplisit pada PRD diberi label **[ASUMSI]** dan perlu divalidasi pada tahap pengujian prototype.

| ID         | Kategori ISO/IEC 25010 | Metrik & Target Spesifik                                                          | Kondisi Ukur / Konteks                                                                             |
| ---------- | ---------------------- | --------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| NFR-FS-01  | Functional Suitability | Akurasi klasifikasi AI **≥ 80%** pada K=14                                        | Diukur menggunakan dataset uji berlabel dan dibandingkan dengan label sebenarnya.                  |
| NFR-PE-01  | Performance Efficiency | Latensi klasifikasi teks **≤ 5 detik [ASUMSI-NFR-01]** per dokumen                | Diukur sejak input dikirim ke proses klasifikasi sampai label kategori ditampilkan pada prototype. |
| NFR-PE-02  | Performance Efficiency | Waktu respons fungsi sistem harus dicatat selama pengujian prototype              | Diukur pada fungsi login, pencarian arsip, penyimpanan data, dan proses klasifikasi.               |
| NFR-SEC-01 | Security               | Sistem menerapkan authentication pada pengguna                                    | Pengguna harus melakukan autentikasi sebelum mengakses fungsi yang membutuhkan login.              |
| NFR-SEC-02 | Security               | Sistem menerapkan Role-Based Access Control                                       | Pengguna hanya dapat menjalankan fungsi sesuai role yang diberikan.                                |
| NFR-SEC-03 | Security               | Data kependudukan dan surat hanya dapat diakses oleh pengguna berwenang           | Pengujian dilakukan menggunakan akun dengan role berbeda.                                          |
| NFR-REL-01 | Reliability            | Fungsi utama harus berjalan sesuai kebutuhan yang ditentukan                      | Pengujian Black-Box dilakukan terhadap fungsi utama sistem.                                        |
| NFR-USE-01 | Usability              | Skor usability **≥ 80%**, dengan acuan hasil penelitian sebesar **82,125%**       | Diukur melalui pengujian usability terhadap pengguna sistem.                                       |
| NFR-MAI-01 | Maintainability        | Modul sistem harus dapat diuji secara terpisah berdasarkan fungsi yang ditentukan | Diverifikasi melalui dokumentasi dan pengujian fungsi.                                             |

### Target Usability

Hasil penelitian pada Desa Gumelem Wetan memberikan nilai usability **82,125%**, dengan:

* Learnability: **84%**
* Flexibility: **77%**
* Effectiveness: **82%**
* Attitude: **85,5%**

Nilai tersebut digunakan sebagai **acuan kualitas**, bukan jaminan bahwa prototype yang dikembangkan akan memperoleh nilai yang sama.

### Target Akurasi AI

Penelitian yang menjadi dasar memberikan hasil:

**Akurasi = 80%**

dengan:

* Data training: 50 data.
* Data testing: 10 data.
* Parameter K-NN: K=14.

Oleh karena itu, prototype menetapkan target awal **akurasi ≥80% pada K=14**.

---

# 5. Kebutuhan Data Minimum Fitur AI

## 5.1 Spesifikasi Input-Output

| Tahap                | Input                | Proses                                        | Output                              |
| -------------------- | -------------------- | --------------------------------------------- | ----------------------------------- |
| 1. Input Surat       | PDF/Scan/Teks mentah | Sistem menerima dokumen atau teks surat       | Data surat                          |
| 2. Ekstraksi Teks    | PDF/Scan             | Mengambil informasi teks yang dapat digunakan | Teks mentah                         |
| 3. Tokenisasi        | Teks mentah          | Memecah teks menjadi token/kata               | Token                               |
| 4. Stopword Removal  | Token                | Menghapus stopword                            | Token terfilter                     |
| 5. Stemming          | Token terfilter      | Stemming Nazief & Adriani                     | Kata dasar                          |
| 6. TF-IDF            | Kata dasar           | Menghitung bobot setiap kata                  | Vektor TF-IDF                       |
| 7. Cosine Similarity | Vektor TF-IDF        | Menghitung kemiripan dengan data latih        | Nilai similarity                    |
| 8. K-NN              | Nilai similarity     | Menentukan K tetangga terdekat dengan K=14    | Prediksi kelas                      |
| 9. Output            | Prediksi kelas       | Menampilkan hasil kepada petugas              | Instansi/Lembaga/Masyarakat/Pribadi |
| 10. Verifikasi       | Hasil AI             | Petugas memeriksa hasil                       | Status hasil/koreksi                |

---

## 5.2 Data Latih Minimum

Prototype membutuhkan **50–100 dataset surat terlabel** sebagai data latih awal.

Setiap data latih minimal memiliki:

| Data            | Keterangan                                   |
| --------------- | -------------------------------------------- |
| Identitas surat | Identifikasi dokumen                         |
| Teks surat      | Teks yang digunakan untuk proses Text Mining |
| Label kategori  | Instansi, Lembaga, Masyarakat, atau Pribadi  |

### Kategori Data

1. **Instansi**
2. **Lembaga**
3. **Masyarakat**
4. **Pribadi**

**Catatan:** Distribusi jumlah data antar kategori perlu diperhatikan agar data latih tidak terlalu didominasi satu kategori.

---

# 6. Business Rules (BR)

| ID    | Aturan Bisnis                                                                                                                                         |
| ----- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| BR-01 | Setiap surat masuk yang diproses AI harus memiliki salah satu dari empat kategori keluaran: Instansi, Lembaga, Masyarakat, atau Pribadi.              |
| BR-02 | Hasil klasifikasi AI merupakan rekomendasi kategori dan bukan keputusan final apabila petugas melakukan verifikasi atau koreksi.                      |
| BR-03 | Petugas dapat melakukan koreksi terhadap hasil klasifikasi apabila kategori yang diberikan AI tidak sesuai.                                           |
| BR-04 | Surat dengan istilah ambigu atau tumpang tindih berpotensi menghasilkan klasifikasi yang tidak sesuai sehingga harus dapat diverifikasi oleh petugas. |
| BR-05 | Proses klasifikasi menggunakan parameter K-NN sebesar K=14.                                                                                           |
| BR-06 | Proses klasifikasi menggunakan preprocessing berupa tokenisasi, stopword removal, dan stemming Nazief & Adriani.                                      |
| BR-07 | Proses klasifikasi menggunakan TF-IDF sebagai pembobotan teks.                                                                                        |
| BR-08 | Proses klasifikasi menggunakan Cosine Similarity untuk mengukur kemiripan dokumen.                                                                    |
| BR-09 | NIK harus unik dalam data kependudukan.                                                                                                               |
| BR-10 | Nomor surat harus memiliki identitas yang dapat dibedakan dari nomor surat lainnya.                                                                   |
| BR-11 | Pembuatan surat keterangan menggunakan data kependudukan yang tersedia dalam sistem.                                                                  |
| BR-12 | Hak akses pengguna ditentukan berdasarkan role pengguna.                                                                                              |
| BR-13 | Data kependudukan dan surat hanya dapat diakses oleh pengguna yang memiliki kewenangan.                                                               |
| BR-14 | Model AI menggunakan data latih yang memiliki label kategori.                                                                                         |
| BR-15 | Sistem tidak menggunakan AI real-time/streaming pada prototype.                                                                                       |
| BR-16 | Sistem tidak menggunakan model AI kompleks berbasis GPU seperti CNN/LLM pada prototype.                                                               |
| BR-17 | Keputusan akhir klasifikasi dalam kondisi ambigu berada pada petugas yang melakukan verifikasi.                                                       |

---

# 7. Matriks Traceability

## 7.1 Traceability FR/NFR terhadap PRD dan Fakta Riset

| ID FR / NFR                | Fitur PRD Terkait                           | Bukti / Dasar Riset                    |
| -------------------------- | ------------------------------------------- | -------------------------------------- |
| FR-AUTH-01 s.d. FR-AUTH-04 | Login & Manajemen Pengguna                  | PRD — Must Have                        |
| FR-SRT-01 s.d. FR-SRT-05   | Pengelolaan Surat Masuk & Pencarian Arsip   | PRD — Must Have; **FAKTA-1**           |
| FR-SRT-06                  | Filter Arsip Berbasis Kategori              | PRD — Could Have                       |
| FR-AI-01 s.d. FR-AI-10     | ★ Auto-Classification Surat Masuk           | PRD — Must Have; **FAKTA-2, FAKTA-3**  |
| FR-VER-01 s.d. FR-VER-04   | Verifikasi/Koreksi Manual Hasil Klasifikasi | PRD — Must Have; **FAKTA-3**           |
| FR-PDD-01 s.d. FR-PDD-08   | Pengelolaan Data Kependudukan               | PRD — Must Have; **FAKTA-4**           |
| FR-SKL-01                  | Pembuatan Surat Keterangan Kelahiran        | PRD — Must Have; **FAKTA-4**           |
| FR-SKM-01                  | Pembuatan Surat Keterangan Kematian         | PRD — Must Have; **FAKTA-4**           |
| FR-SKP-01                  | Pembuatan Surat Keterangan Pindah           | PRD — Must Have; **FAKTA-4**           |
| FR-SKD-01                  | Pembuatan Surat Keterangan Domisili         | PRD — Must Have; **FAKTA-4**           |
| FR-SRT-07                  | Pencetakan Surat Keterangan                 | PRD — Must Have; **FAKTA-4**           |
| FR-DASH-01                 | Dashboard Administrasi                      | PRD — Should Have                      |
| FR-LAP-01 s.d. FR-LAP-03   | Laporan Administrasi                        | PRD — Should Have                      |
| FR-HIS-01                  | Riwayat Perubahan Data                      | PRD — Could Have                       |
| NFR-FS-01                  | ★ Auto-Classification                       | PRD — Fitur AI; **FAKTA-2**            |
| NFR-PE-01                  | ★ Auto-Classification / Respon Sistem       | PRD — Fitur AI                         |
| NFR-PE-02                  | Sistem Website                              | PRD — Platform & Stack                 |
| NFR-SEC-01                 | Login & Manajemen Pengguna                  | PRD — Must Have                        |
| NFR-SEC-02                 | Manajemen Pengguna                          | PRD — Must Have                        |
| NFR-SEC-03                 | Pengelolaan Data Kependudukan & Surat       | PRD — Must Have; **FAKTA-4**           |
| NFR-REL-01                 | Seluruh fungsi sistem                       | PRD — Scope fitur; **FAKTA-5**         |
| NFR-USE-01                 | Sistem administrasi terotomatisasi          | PRD — Kebutuhan usability; **FAKTA-5** |
| NFR-MAI-01                 | Sistem Website                              | PRD — Platform & Stack                 |

---

# 8. Prioritas Kebutuhan

Prioritas kebutuhan sistem menggunakan metode **MoSCoW**:

### Must Have

Fungsi yang wajib tersedia agar prototype dapat memenuhi tujuan utama:

* Authentication & manajemen pengguna.
* Pengelolaan surat masuk.
* Pencarian arsip.
* ★ Auto-Classification Surat Masuk.
* ★ Preprocessing.
* ★ TF-IDF.
* ★ Cosine Similarity.
* ★ K-NN K=14.
* ★ Empat kategori surat.
* Verifikasi dan koreksi hasil AI.
* Pengelolaan data kependudukan.
* Pembuatan surat keterangan.
* Pencetakan surat.

### Should Have

* Dashboard administrasi.
* Laporan arsip.
* Laporan kependudukan.

### Could Have

* Filter arsip berdasarkan kategori.
* Riwayat perubahan data.

### Won't Have

* AI real-time/streaming.
* CNN/LLM atau model AI kompleks berbasis GPU.
* Integrasi API eksternal nasional.
* Aplikasi mobile native.

---

# 9. Kriteria Penerimaan Utama

Prototype dianggap memenuhi kebutuhan apabila:

1. Pengguna dapat melakukan login sesuai hak akses.
2. Petugas dapat memasukkan dan mencari arsip surat.
3. Sistem dapat menjalankan pipeline preprocessing teks.
4. Sistem dapat menghasilkan pembobotan TF-IDF.
5. Sistem dapat menghitung Cosine Similarity.
6. Sistem dapat melakukan klasifikasi menggunakan K-NN dengan K=14.
7. Sistem dapat menghasilkan salah satu kategori:

   * Instansi;
   * Lembaga;
   * Masyarakat;
   * Pribadi.
8. Petugas dapat memverifikasi dan mengoreksi hasil klasifikasi.
9. Sistem dapat mengelola data penduduk.
10. Sistem dapat mencatat data kelahiran, kematian, dan perpindahan.
11. Sistem dapat membuat surat keterangan domisili, kelahiran, kematian, dan pindah.
12. Sistem dapat mencetak surat keterangan.
13. Sistem dapat menyediakan dashboard dan laporan sesuai prioritas pengembangan.
14. Pengujian fungsi utama dapat dilakukan dengan Black-Box Testing.
15. Akurasi klasifikasi AI mencapai target awal **≥80% pada K=14**.
16. Usability prototype ditargetkan **≥80%**, dengan **82,125%** sebagai acuan hasil penelitian sebelumnya.

---

# 10. Batas Akhir Dokumen SRS

Dokumen ini berhenti pada level **kebutuhan perangkat lunak dan spesifikasi perilaku sistem**.

Detail berikut berada di luar cakupan SRS ini:

* Struktur database/ERD mendalam.
* Data Flow Diagram (DFD).
* Arsitektur aplikasi.
* Struktur server.
* Algoritma dalam bentuk kode PHP/JavaScript.
* Struktur folder proyek.
* Implementasi MySQL.
* Desain UI/UX visual.
* Deployment.
* Konfigurasi infrastruktur.

Hal-hal tersebut dapat dikembangkan pada dokumen lanjutan seperti **HLD (High-Level Design), LLD (Low-Level Design), Database Design, dan Implementation Specification**.
