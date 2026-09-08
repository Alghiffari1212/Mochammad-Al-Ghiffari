# DRAF USER STORIES

## Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI

---

## Epik 1 — Authentication & User Management

### US-AUTH-01

* **ID Story:** US-AUTH-01
* **User Story:** Sebagai **Administrator**, Saya ingin melakukan validasi kredensial login pengguna, Sehingga hanya pengguna yang memiliki akun valid dapat mengakses sistem.
* **Prioritas:** Must Have
* **Traceability:** FR-AUTH-01 | NFR-SEC-01
* **Acceptance Criteria:**

  1. Sistem menerima pengguna apabila username/email dan password valid.
  2. Sistem menolak login apabila kredensial tidak valid.

### US-AUTH-02

* **ID Story:** US-AUTH-02
* **User Story:** Sebagai **Pengguna**, Saya ingin mendapatkan informasi ketika login gagal, Sehingga saya mengetahui bahwa kredensial yang dimasukkan tidak sesuai.
* **Prioritas:** Must Have
* **Traceability:** FR-AUTH-02 | NFR-SEC-01
* **Acceptance Criteria:**

  1. Sistem menolak akses ketika kredensial salah.
  2. Sistem menampilkan informasi kegagalan login.

### US-AUTH-03

* **ID Story:** US-AUTH-03
* **User Story:** Sebagai **Administrator**, Saya ingin mengatur hak akses berdasarkan role pengguna, Sehingga setiap pengguna hanya dapat mengakses fitur sesuai kewenangannya.
* **Prioritas:** Must Have
* **Traceability:** FR-AUTH-03 | NFR-SEC-02
* **Acceptance Criteria:**

  1. Sistem memberikan akses berdasarkan role pengguna.
  2. Pengguna tidak dapat mengakses fitur di luar kewenangannya.

### US-AUTH-04

* **ID Story:** US-AUTH-04
* **User Story:** Sebagai **Administrator**, Saya ingin mengelola akun pengguna, Sehingga akun dan hak akses pengguna dapat dikelola sesuai kebutuhan sistem.
* **Prioritas:** Must Have
* **Traceability:** FR-AUTH-04 | NFR-SEC-02
* **Acceptance Criteria:**

  1. Administrator dapat menambah dan memperbarui akun pengguna.
  2. Perubahan akun tersimpan dalam sistem.

---

# Epik 2 — Pengelolaan Surat Masuk & Arsip

### US-SRT-01

* **ID Story:** US-SRT-01
* **User Story:** Sebagai **Petugas Kesekretariatan**, Saya ingin mencatat data surat masuk secara digital, Sehingga arsip surat tidak lagi bergantung pada pencatatan manual.
* **Prioritas:** Must Have
* **Traceability:** FR-SRT-01
* **Acceptance Criteria:**

  1. Petugas dapat memasukkan data surat masuk.
  2. Data surat tersimpan sebagai arsip digital.

### US-SRT-02

* **ID Story:** US-SRT-02
* **User Story:** Sebagai **Petugas Kesekretariatan**, Saya ingin mengunggah dokumen surat, Sehingga dokumen fisik/hasil scan dapat disimpan bersama informasi arsipnya.
* **Prioritas:** Must Have
* **Traceability:** FR-SRT-02
* **Acceptance Criteria:**

  1. Petugas dapat mengunggah dokumen surat.
  2. Dokumen dapat diakses dari arsip surat terkait.

### US-SRT-03

* **ID Story:** US-SRT-03
* **User Story:** Sebagai **Petugas Kesekretariatan**, Saya ingin melihat daftar dan detail surat masuk, Sehingga saya dapat mengetahui informasi setiap arsip yang tersimpan.
* **Prioritas:** Must Have
* **Traceability:** FR-SRT-03
* **Acceptance Criteria:**

  1. Sistem menampilkan daftar surat masuk.
  2. Petugas dapat membuka informasi detail suatu surat.

### US-SRT-04

* **ID Story:** US-SRT-04
* **User Story:** Sebagai **Petugas Kesekretariatan**, Saya ingin mencari arsip surat berdasarkan kriteria tertentu, Sehingga dokumen yang dibutuhkan dapat ditemukan dengan lebih mudah.
* **Prioritas:** Must Have
* **Traceability:** FR-SRT-04, FR-SRT-05 | NFR-PE-02
* **Acceptance Criteria:**

  1. Petugas dapat memasukkan kriteria pencarian.
  2. Sistem menampilkan arsip yang sesuai dengan kriteria.

---

# Epik 3 — AI Auto-Classification Surat Masuk

### US-AI-01

* **ID Story:** US-AI-01
* **User Story:** Sebagai **Petugas Kesekretariatan**, Saya ingin memasukkan teks surat untuk diproses oleh AI, Sehingga surat dapat dianalisis secara otomatis.
* **Prioritas:** Must Have
* **Traceability:** FR-AI-01
* **Acceptance Criteria:**

  1. Sistem menerima teks surat sebagai input.
  2. Teks dapat diproses oleh pipeline klasifikasi.

### US-AI-02

* **ID Story:** US-AI-02
* **User Story:** Sebagai **Petugas Kesekretariatan**, Saya ingin sistem melakukan preprocessing terhadap teks surat, Sehingga teks menjadi lebih sesuai untuk proses klasifikasi.
* **Prioritas:** Must Have
* **Traceability:** FR-AI-02, FR-AI-03, FR-AI-04
* **Acceptance Criteria:**

  1. Sistem melakukan tokenisasi dan Stopword Removal.
  2. Sistem melakukan Stemming Nazief & Adriani terhadap teks.

### US-AI-03

* **ID Story:** US-AI-03
* **User Story:** Sebagai **Petugas Kesekretariatan**, Saya ingin teks surat diubah menjadi bobot TF-IDF, Sehingga karakteristik teks dapat digunakan dalam proses klasifikasi.
* **Prioritas:** Must Have
* **Traceability:** FR-AI-05
* **Acceptance Criteria:**

  1. Sistem menghitung bobot TF-IDF dari teks hasil preprocessing.
  2. Sistem menghasilkan representasi vektor TF-IDF.

### US-AI-04

* **ID Story:** US-AI-04
* **User Story:** Sebagai **Petugas Kesekretariatan**, Saya ingin sistem menghitung Cosine Similarity terhadap data latih, Sehingga tingkat kemiripan surat dengan data yang telah dikategorikan dapat diketahui.
* **Prioritas:** Must Have
* **Traceability:** FR-AI-06
* **Acceptance Criteria:**

  1. Sistem menghitung nilai Cosine Similarity.
  2. Nilai similarity digunakan dalam proses klasifikasi.

### US-AI-05

* **ID Story:** US-AI-05
* **User Story:** Sebagai **Petugas Kesekretariatan**, Saya ingin sistem mengklasifikasikan surat menggunakan K-NN dengan K=14, Sehingga surat dapat memperoleh rekomendasi kategori secara otomatis.
* **Prioritas:** Must Have
* **Traceability:** FR-AI-07 | NFR-FS-01
* **Acceptance Criteria:**

  1. Sistem menggunakan nilai K=14.
  2. Sistem menghasilkan prediksi berdasarkan data tetangga terdekat.

### US-AI-06

* **ID Story:** US-AI-06
* **User Story:** Sebagai **Petugas Kesekretariatan**, Saya ingin sistem memberikan kategori Instansi, Lembaga, Masyarakat, atau Pribadi, Sehingga surat dapat dikelompokkan secara otomatis.
* **Prioritas:** Must Have
* **Traceability:** FR-AI-08 | NFR-FS-01
* **Acceptance Criteria:**

  1. Hasil klasifikasi merupakan salah satu dari empat kategori.
  2. Kategori hasil klasifikasi ditampilkan kepada petugas.

### US-AI-07

* **ID Story:** US-AI-07
* **User Story:** Sebagai **Petugas Kesekretariatan**, Saya ingin melihat rekomendasi hasil klasifikasi AI, Sehingga saya dapat meninjau kategori surat sebelum menetapkan kategori akhir.
* **Prioritas:** Must Have
* **Traceability:** FR-AI-09, FR-VER-01 | NFR-PE-01
* **Acceptance Criteria:**

  1. Sistem menampilkan kategori hasil prediksi AI.
  2. Hasil klasifikasi dapat ditinjau oleh petugas.

### US-AI-08

* **ID Story:** US-AI-08
* **User Story:** Sebagai **Petugas Kesekretariatan**, Saya ingin sistem menggunakan dataset surat terlabel sebagai data latih, Sehingga proses klasifikasi memiliki dasar pembelajaran yang sesuai.
* **Prioritas:** Must Have
* **Traceability:** FR-AI-10 | NFR-FS-01
* **Acceptance Criteria:**

  1. Sistem menggunakan dataset surat yang telah memiliki label.
  2. Dataset awal berada pada rentang 50–100 data terlabel.

---

# Epik 4 — Verifikasi & Koreksi Hasil AI

### US-VER-01

* **ID Story:** US-VER-01
* **User Story:** Sebagai **Petugas Kesekretariatan**, Saya ingin meninjau rekomendasi kategori dari AI, Sehingga saya dapat memastikan klasifikasi surat sesuai dengan isi surat.
* **Prioritas:** Must Have
* **Traceability:** FR-VER-01 | NFR-FS-01
* **Acceptance Criteria:**

  1. Rekomendasi AI ditampilkan sebelum kategori akhir ditetapkan.
  2. Petugas dapat melakukan pemeriksaan terhadap rekomendasi.

### US-VER-02

* **ID Story:** US-VER-02
* **User Story:** Sebagai **Petugas Kesekretariatan**, Saya ingin mengubah kategori surat ketika hasil AI salah atau ambigu, Sehingga arsip memiliki kategori akhir yang sesuai.
* **Prioritas:** Must Have
* **Traceability:** FR-VER-02, FR-VER-03
* **Acceptance Criteria:**

  1. Petugas dapat memilih kategori yang benar.
  2. Sistem menerima perubahan kategori yang dilakukan petugas.

### US-VER-03

* **ID Story:** US-VER-03
* **User Story:** Sebagai **Petugas Kesekretariatan**, Saya ingin menyimpan kategori akhir hasil verifikasi, Sehingga arsip surat memiliki klasifikasi final yang dapat digunakan.
* **Prioritas:** Must Have
* **Traceability:** FR-VER-04
* **Acceptance Criteria:**

  1. Sistem menyimpan kategori setelah verifikasi.
  2. Kategori akhir dapat ditampilkan kembali pada arsip.

---

# Epik 5 — Pengelolaan Data Kependudukan

### US-PDD-01

* **ID Story:** US-PDD-01
* **User Story:** Sebagai **Perangkat Desa**, Saya ingin mencatat data penduduk secara terstruktur, Sehingga data kependudukan tidak lagi bergantung pada pembukuan manual.
* **Prioritas:** Must Have
* **Traceability:** FR-PDD-01 | NFR-SEC-03
* **Acceptance Criteria:**

  1. Perangkat Desa dapat memasukkan data penduduk.
  2. Data tersimpan secara terstruktur.

### US-PDD-02

* **ID Story:** US-PDD-02
* **User Story:** Sebagai **Perangkat Desa**, Saya ingin mencari data penduduk berdasarkan kriteria tertentu, Sehingga data warga yang dibutuhkan dapat ditemukan dengan mudah.
* **Prioritas:** Must Have
* **Traceability:** FR-PDD-02 | NFR-PE-02
* **Acceptance Criteria:**

  1. Perangkat Desa dapat melakukan pencarian.
  2. Sistem menampilkan data penduduk yang sesuai.

### US-PDD-03

* **ID Story:** US-PDD-03
* **User Story:** Sebagai **Perangkat Desa**, Saya ingin memperbarui data penduduk, Sehingga informasi kependudukan tetap sesuai dengan kondisi terbaru.
* **Prioritas:** Must Have
* **Traceability:** FR-PDD-03 | NFR-SEC-03
* **Acceptance Criteria:**

  1. Perangkat Desa dapat mengubah data penduduk.
  2. Data yang telah diperbarui tersimpan pada sistem.

### US-PDD-04

* **ID Story:** US-PDD-04
* **User Story:** Sebagai **Perangkat Desa**, Saya ingin mencatat data kelahiran, kematian, dan perpindahan penduduk, Sehingga perubahan status kependudukan dapat terdokumentasi secara terstruktur.
* **Prioritas:** Must Have
* **Traceability:** FR-PDD-04, FR-PDD-05, FR-PDD-06 | NFR-SEC-03
* **Acceptance Criteria:**

  1. Sistem menyediakan pencatatan kelahiran, kematian, dan perpindahan.
  2. Data setiap kejadian tersimpan pada sistem.

### US-PDD-05

* **ID Story:** US-PDD-05
* **User Story:** Sebagai **Perangkat Desa**, Saya ingin sistem memvalidasi keunikan NIK, Sehingga tidak terjadi duplikasi identitas penduduk.
* **Prioritas:** Must Have
* **Traceability:** FR-PDD-07 | NFR-SEC-03
* **Acceptance Criteria:**

  1. Sistem memeriksa NIK ketika data penduduk disimpan.
  2. Sistem menolak NIK yang telah terdaftar.

### US-PDD-06

* **ID Story:** US-PDD-06
* **User Story:** Sebagai **Perangkat Desa**, Saya ingin sistem memvalidasi keunikan nomor surat, Sehingga tidak terjadi penggunaan nomor surat yang sama.
* **Prioritas:** Must Have
* **Traceability:** FR-PDD-08
* **Acceptance Criteria:**

  1. Sistem memeriksa nomor surat sebelum penyimpanan.
  2. Sistem menolak nomor surat yang sudah digunakan.

---

# Epik 6 — Pembuatan & Pencetakan Surat Keterangan

### US-SKL-01

* **ID Story:** US-SKL-01
* **User Story:** Sebagai **Perangkat Desa**, Saya ingin membuat Surat Keterangan Lahir berdasarkan data penduduk, Sehingga pelayanan administrasi kelahiran dapat dilakukan secara lebih terstruktur.
* **Prioritas:** Must Have
* **Traceability:** FR-SKL-01 | NFR-USE-01
* **Acceptance Criteria:**

  1. Perangkat Desa dapat memilih layanan Surat Keterangan Lahir.
  2. Sistem menghasilkan dokumen berdasarkan data yang tersedia.

### US-SKM-01

* **ID Story:** US-SKM-01
* **User Story:** Sebagai **Perangkat Desa**, Saya ingin membuat Surat Keterangan Kematian berdasarkan data penduduk, Sehingga proses administrasi kematian dapat dilakukan secara lebih terstruktur.
* **Prioritas:** Must Have
* **Traceability:** FR-SKM-01 | NFR-USE-01
* **Acceptance Criteria:**

  1. Perangkat Desa dapat memilih layanan Surat Keterangan Kematian.
  2. Sistem menghasilkan dokumen surat berdasarkan data yang tersedia.

### US-SKP-01

* **ID Story:** US-SKP-01
* **User Story:** Sebagai **Perangkat Desa**, Saya ingin membuat Surat Keterangan Pindah berdasarkan data penduduk, Sehingga proses administrasi perpindahan dapat dilakukan secara lebih terstruktur.
* **Prioritas:** Must Have
* **Traceability:** FR-SKP-01 | NFR-USE-01
* **Acceptance Criteria:**

  1. Perangkat Desa dapat memilih layanan Surat Keterangan Pindah.
  2. Sistem menghasilkan dokumen surat berdasarkan data yang tersedia.

### US-SKD-01

* **ID Story:** US-SKD-01
* **User Story:** Sebagai **Perangkat Desa**, Saya ingin membuat Surat Keterangan Domisili berdasarkan data penduduk, Sehingga proses pelayanan administrasi domisili dapat dilakukan dengan lebih mudah.
* **Prioritas:** Must Have
* **Traceability:** FR-SKD-01 | NFR-USE-01
* **Acceptance Criteria:**

  1. Perangkat Desa dapat memilih layanan Surat Keterangan Domisili.
  2. Sistem menghasilkan dokumen surat berdasarkan data yang tersedia.

### US-SRT-05

* **ID Story:** US-SRT-05
* **User Story:** Sebagai **Perangkat Desa**, Saya ingin mencetak surat keterangan yang telah dibuat, Sehingga dokumen dapat digunakan untuk kebutuhan administrasi pelayanan.
* **Prioritas:** Must Have
* **Traceability:** FR-SRT-07 | NFR-USE-01
* **Acceptance Criteria:**

  1. Sistem menyediakan dokumen surat yang siap dicetak.
  2. Perangkat Desa dapat menjalankan proses pencetakan.

---

# Epik 7 — Dashboard Administrasi

### US-DASH-01

* **ID Story:** US-DASH-01
* **User Story:** Sebagai **Pimpinan**, Saya ingin melihat ringkasan aktivitas administrasi, Sehingga saya dapat memantau kondisi administrasi secara lebih mudah.
* **Prioritas:** Should Have
* **Traceability:** FR-DASH-01
* **Acceptance Criteria:**

  1. Dashboard menampilkan ringkasan aktivitas administrasi.
  2. Pimpinan dapat mengakses dashboard sesuai hak aksesnya.

---

# Epik 8 — Laporan Administrasi

### US-LAP-01

* **ID Story:** US-LAP-01
* **User Story:** Sebagai **Pimpinan**, Saya ingin melihat laporan arsip surat, Sehingga saya dapat memantau dan mengevaluasi pengelolaan arsip.
* **Prioritas:** Should Have
* **Traceability:** FR-LAP-01
* **Acceptance Criteria:**

  1. Sistem dapat menampilkan laporan arsip surat.
  2. Pimpinan dapat mengakses laporan sesuai hak akses.

### US-LAP-02

* **ID Story:** US-LAP-02
* **User Story:** Sebagai **Pimpinan**, Saya ingin melihat laporan kependudukan, Sehingga saya dapat memperoleh informasi mengenai kondisi administrasi kependudukan.
* **Prioritas:** Should Have
* **Traceability:** FR-LAP-02
* **Acceptance Criteria:**

  1. Sistem dapat menghasilkan laporan kependudukan.
  2. Pimpinan dapat melihat laporan sesuai kewenangannya.

### US-LAP-03

* **ID Story:** US-LAP-03
* **User Story:** Sebagai **Pimpinan**, Saya ingin melihat rekapitulasi aktivitas administrasi, Sehingga saya dapat melakukan monitoring terhadap aktivitas sistem.
* **Prioritas:** Should Have
* **Traceability:** FR-LAP-03
* **Acceptance Criteria:**

  1. Sistem menampilkan rekapitulasi aktivitas administrasi.
  2. Informasi dapat digunakan oleh pimpinan untuk melakukan monitoring.

---

# Rekapitulasi User Stories

| Epik                             | Jumlah Story | Must Have | Should Have |
| -------------------------------- | -----------: | --------: | ----------: |
| Authentication & User Management |            4 |         4 |           0 |
| Pengelolaan Surat & Arsip        |            5 |         5 |           0 |
| AI Auto-Classification           |            8 |         8 |           0 |
| Verifikasi & Koreksi AI          |            3 |         3 |           0 |
| Data Kependudukan                |            6 |         6 |           0 |
| Pembuatan & Pencetakan Surat     |            5 |         5 |           0 |
| Dashboard                        |            1 |         0 |           1 |
| Laporan                          |            3 |         0 |           3 |
| **Total**                        |       **35** |    **31** |       **4** |

### Keterlacakan Utama

**PRD → SRS → User Story → Acceptance Criteria**

Contoh untuk fitur AI:

**Fitur PRD:** Auto-Classification Surat Masuk
↓
**FR-AI-01 s.d. FR-AI-10**
↓
**US-AI-01 s.d. US-AI-08**
↓
**Acceptance Criteria** untuk input teks → preprocessing → TF-IDF → Cosine Similarity → K-NN K=14 → kategori → verifikasi petugas.

Dengan struktur ini, **35 User Stories** masih berada dalam batas kebutuhan SRS yang Anda berikan dan tidak memasukkan fitur **Could Have** maupun **Won't Have**.
