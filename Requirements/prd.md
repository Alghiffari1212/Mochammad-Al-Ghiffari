# DRAF PRODUCT REQUIREMENT DOCUMENT (PRD)

## Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI

### 1. Ringkasan Eksekutif

**Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI** merupakan sistem berbasis website yang dirancang untuk membantu instansi dan pemerintahan desa dalam mengelola arsip surat masuk serta administrasi kependudukan secara lebih terstruktur dan efisien.

Produk ini berfokus pada dua kebutuhan utama, yaitu **digitalisasi pengelolaan arsip dan administrasi** serta **otomatisasi klasifikasi surat masuk menggunakan AI**. Sistem akan membantu petugas mengurangi proses pencatatan dan pengelompokan dokumen secara manual, mempermudah pencarian arsip, serta mendukung perangkat desa dalam mengelola data kependudukan dan membuat surat keterangan.

Fitur AI menggunakan pendekatan **Text Mining dan K-Nearest Neighbor (K-NN)** untuk mengklasifikasikan surat masuk ke dalam kategori **Instansi, Lembaga, Masyarakat, dan Pribadi**.

---

## 2. Problem Statement & Bukti

### Problem Statement

Pengelolaan arsip surat masuk dan administrasi kependudukan yang masih dilakukan secara manual atau melalui pembukuan menyebabkan:

* Dokumen sulit ditemukan kembali.
* Distribusi informasi menjadi terlambat.
* Pelayanan publik berpotensi mengalami keterlambatan.
* Data memiliki risiko kehilangan atau kerusakan.
* Proses pencatatan membutuhkan waktu.
* Surat berpotensi mengalami salah kategorisasi.
* Perangkat desa harus melakukan pencatatan data dan pembuatan surat secara berulang.

### Bukti Fakta vs Asumsi

| Jenis         | Pernyataan                                                                                                                                                       |
| ------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **FAKTA 1**   | Penelitian di Balai Pelestarian Cagar Budaya Jawa Timur menunjukkan pengelolaan arsip manual menyebabkan kendala pencarian dokumen dan keterlambatan distribusi. |
| **FAKTA 2**   | Klasifikasi otomatis menggunakan K-NN dengan TF-IDF dan Cosine Similarity menghasilkan akurasi 80% pada 60 data uji dengan 50 data training dan 10 data testing. |
| **FAKTA 3**   | Penelitian tersebut menemukan kesalahan klasifikasi pada dokumen dengan istilah ambigu atau tumpang tindih.                                                      |
| **FAKTA 4**   | Penelitian di Desa Gumelem Wetan menunjukkan pengolahan data kependudukan seperti kelahiran, kematian, dan perpindahan masih menggunakan pembukuan manual.       |
| **FAKTA 5**   | Sistem pada penelitian Desa Gumelem Wetan memperoleh kelayakan usability sebesar 82,125% dan pengujian Black-Box berhasil 100%.                                  |
| **ASUMSI-01** | Digitalisasi arsip dapat membantu petugas melakukan pencarian dokumen lebih cepat dibandingkan pencarian melalui pembukuan manual.                               |
| **ASUMSI-02** | Sistem dapat digunakan oleh petugas dengan kemampuan komputer dasar.                                                                                             |
| **ASUMSI-03** | Data surat yang tersedia memiliki informasi teks yang cukup untuk dilakukan klasifikasi otomatis.                                                                |
| **ASUMSI-04** | Instansi memiliki minimal 50–100 data surat yang dapat digunakan sebagai data latih awal.                                                                        |

---

## 3. Target User & Stakeholder

| Peran                                    | Kebutuhan                                                                          | Pengaruh |
| ---------------------------------------- | ---------------------------------------------------------------------------------- | -------- |
| **Petugas Kesekretariatan / Tata Usaha** | Mengelola, mencari, mencatat, dan mengklasifikasikan surat masuk dengan cepat.     | Tinggi   |
| **Perangkat Desa / Admin Kelurahan**     | Mengelola data kependudukan dan membuat surat keterangan secara lebih terstruktur. | Tinggi   |
| **Masyarakat / Warga**                   | Mendapatkan pelayanan administrasi dengan lebih cepat.                             | Tinggi   |
| **Pimpinan Instansi / Kepala Desa**      | Memantau aktivitas administrasi dan mendapatkan laporan.                           | Tinggi   |
| **Tim IT / Administrator Sistem**        | Mengelola pengguna dan menjaga sistem agar dapat digunakan dengan baik.            | Sedang   |

---

## 4. Value Proposition

### Pain yang Dikurangi

* Mengurangi pencatatan arsip secara manual.
* Mengurangi waktu pencarian dokumen.
* Mengurangi pekerjaan berulang dalam administrasi.
* Mengurangi risiko kesalahan dalam pengelompokan surat.
* Mengurangi keterlambatan pelayanan akibat pencarian atau pengolahan data secara manual.

### Gain yang Diciptakan

* Arsip menjadi lebih terstruktur.
* Dokumen lebih mudah ditemukan.
* Surat masuk dapat dibantu diklasifikasikan secara otomatis.
* Data kependudukan dapat dikelola secara terpusat.
* Pembuatan surat keterangan menjadi lebih praktis.
* Pimpinan dapat memperoleh informasi administrasi dan laporan dengan lebih mudah.

### Mengapa AI Bukan Gimmick?

Fitur AI memiliki hubungan langsung dengan permasalahan utama, yaitu **banyaknya surat masuk yang harus dibaca dan dikelompokkan secara manual**.

AI digunakan untuk memberikan rekomendasi kategori surat berdasarkan karakteristik teks. Dengan demikian, petugas tidak perlu selalu melakukan proses klasifikasi dari awal secara manual.

Model yang digunakan juga sesuai dengan konstrain prototype karena **K-NN berbasis teks merupakan pendekatan ringan** yang tidak membutuhkan GPU berbiaya tinggi.

AI tidak diposisikan sebagai pengganti petugas, tetapi sebagai **alat bantu klasifikasi**. Petugas tetap memiliki kewenangan untuk memeriksa dan memperbaiki hasil klasifikasi, terutama ketika surat memiliki istilah ambigu.

---

# 5. Tujuan Produk & KPI

| Tujuan                                | KPI                                                                 | Cara Mengukur                                                        |
| ------------------------------------- | ------------------------------------------------------------------- | -------------------------------------------------------------------- |
| Mempermudah pengelolaan arsip         | ≥ 80% pengguna dapat menemukan arsip yang dibutuhkan                | Pengujian tugas pencarian kepada pengguna                            |
| Mengurangi waktu klasifikasi surat    | Waktu klasifikasi rata-rata lebih rendah dibandingkan proses manual | Membandingkan waktu klasifikasi manual dan dengan bantuan AI         |
| Membantu klasifikasi surat            | Akurasi prototype ditargetkan ≥ 80%                                 | Evaluasi hasil prediksi terhadap label sebenarnya                    |
| Mempermudah administrasi kependudukan | ≥ 80% pengguna menyatakan sistem mudah digunakan                    | Kuesioner usability                                                  |
| Mengurangi kesalahan pencatatan       | Jumlah kesalahan pencatatan lebih rendah dibandingkan proses manual | Membandingkan hasil pencatatan sebelum dan sesudah penggunaan sistem |
| Mendukung pelayanan publik            | Waktu pemrosesan administrasi lebih singkat                         | Pengukuran durasi proses administrasi                                |

**Catatan:** Target KPI selain akurasi merupakan **[ASUMSI-05]** dan perlu divalidasi melalui pengujian prototype.

---

# 6. Scope Fitur 3 Bulan — MoSCoW

| Prioritas       | Fitur                             | Keterangan                                                              |
| --------------- | --------------------------------- | ----------------------------------------------------------------------- |
| **Must Have**   | Login & manajemen pengguna        | Membatasi akses sesuai pengguna sistem.                                 |
| **Must Have**   | Pengelolaan surat masuk           | Mencatat dan menyimpan data surat masuk secara digital.                 |
| **Must Have**   | Pencarian arsip                   | Membantu pengguna menemukan arsip yang tersimpan.                       |
| **Must Have**   | ★ Auto-Classification Surat Masuk | Mengklasifikasikan surat menggunakan Text Mining dan K-NN.              |
| **Must Have**   | ★ Preprocessing teks              | Tokenisasi, Stopword Removal, dan Stemming Nazief & Adriani.            |
| **Must Have**   | ★ TF-IDF                          | Mengubah teks menjadi representasi berbobot untuk proses klasifikasi.   |
| **Must Have**   | ★ Cosine Similarity               | Mengukur kemiripan antara dokumen surat.                                |
| **Must Have**   | ★ K-NN K=14                       | Menentukan kategori surat berdasarkan data latih.                       |
| **Must Have**   | ★ Kategori surat                  | Instansi, Lembaga, Masyarakat, dan Pribadi.                             |
| **Must Have**   | Verifikasi hasil klasifikasi      | Petugas dapat memeriksa dan memperbaiki kategori yang diberikan AI.     |
| **Must Have**   | Pengelolaan data kependudukan     | Mencatat data penduduk dan perubahan data.                              |
| **Must Have**   | Pembuatan surat keterangan        | Membantu pembuatan surat berdasarkan data kependudukan.                 |
| **Should Have** | Dashboard administrasi            | Menampilkan ringkasan aktivitas administrasi.                           |
| **Should Have** | Laporan administrasi              | Membantu pimpinan melihat rekap aktivitas.                              |
| **Could Have**  | Filter arsip berdasarkan kategori | Mempercepat penyaringan dokumen.                                        |
| **Could Have**  | Riwayat perubahan data            | Menampilkan perubahan yang dilakukan pada data.                         |
| **Won't Have**  | AI real-time                      | Tidak menjadi bagian prototype karena keterbatasan waktu dan komputasi. |
| **Won't Have**  | Model AI kompleks berbasis GPU    | Tidak digunakan karena konstrain prototype.                             |
| **Won't Have**  | Integrasi sistem eksternal        | Tidak menjadi fokus prototype 3 bulan.                                  |

---

# 7. Non-Goals

Hal-hal berikut **tidak menjadi tujuan produk** pada tahap prototype:

1. Menggantikan sepenuhnya keputusan petugas dalam mengklasifikasikan surat.
2. Mengembangkan model AI kompleks yang membutuhkan GPU berbiaya tinggi.
3. Menyediakan validasi AI secara real-time.
4. Membangun integrasi dengan berbagai sistem pemerintahan eksternal.
5. Mengembangkan aplikasi mobile native.
6. Membuat sistem dengan skala deployment nasional.
7. Membahas arsitektur server, desain database secara mendalam, DFD, ERD, maupun implementasi kode karena berada pada tahap SRS/HLD/LLD.

---

# 8. Asumsi & Risiko Utama + Mitigasi

| Asumsi/Risiko                                                             | Dampak                                              | Mitigasi                                                                                                  |
| ------------------------------------------------------------------------- | --------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| **[ASUMSI-06]** Tersedia minimal 50–100 data surat untuk data latih awal. | Model AI kurang optimal jika data terlalu sedikit.  | Mengumpulkan dan membersihkan data surat yang tersedia sebelum pelatihan.                                 |
| Istilah dalam surat memiliki makna yang ambigu atau tumpang tindih.       | Surat dapat salah diklasifikasikan.                 | Menyediakan verifikasi dan koreksi hasil klasifikasi oleh petugas.                                        |
| Dataset tidak seimbang antar kategori.                                    | Model dapat lebih sering memilih kategori tertentu. | Memastikan setiap kategori memiliki data latih yang memadai.                                              |
| Data surat memiliki format atau kualitas teks yang berbeda-beda.          | Hasil preprocessing dan klasifikasi dapat menurun.  | Menetapkan standar data yang digunakan sebagai input prototype.                                           |
| Pengguna belum terbiasa menggunakan sistem digital.                       | Adopsi sistem rendah.                               | Menyediakan antarmuka sederhana dan panduan penggunaan.                                                   |
| Waktu pengembangan hanya satu semester.                                   | Fitur dapat melebihi kemampuan pengembangan.        | Mengutamakan fitur **Must Have** berdasarkan prioritas MoSCoW.                                            |
| Akurasi AI belum memenuhi target.                                         | Hasil klasifikasi kurang dapat diandalkan.          | Melakukan evaluasi data latih, preprocessing, dan parameter K-NN serta menyediakan validasi oleh petugas. |
| Terjadi kehilangan atau kerusakan data.                                   | Arsip dan administrasi dapat terganggu.             | Menyediakan mekanisme pencadangan data sebagai **[ASUMSI-07]**.                                           |

---

## Kesimpulan PRD

Produk yang dikembangkan berfokus pada **digitalisasi arsip surat dan administrasi kependudukan**, dengan AI sebagai fitur pendukung untuk mengotomatisasi klasifikasi surat masuk.

Prioritas prototype adalah menghasilkan sistem yang mampu:

1. Mengelola arsip surat secara digital.
2. Mempermudah pencarian dokumen.
3. ★ Mengklasifikasikan surat masuk secara otomatis menggunakan **TF-IDF, Cosine Similarity, dan K-NN K=14**.
4. Memungkinkan petugas melakukan verifikasi terhadap hasil AI.
5. Mengelola data kependudukan secara terstruktur.
6. Membantu pembuatan surat keterangan.
7. Menyediakan informasi dan laporan bagi pimpinan.

Keberhasilan prototype terutama dinilai melalui **akurasi klasifikasi AI, efisiensi proses administrasi, kemudahan penggunaan, dan keberhasilan fungsi utama sistem**.
