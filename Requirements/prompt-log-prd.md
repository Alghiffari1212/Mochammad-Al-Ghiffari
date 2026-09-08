
Semua variabel pada bagian `[Konteks]` telah diisi secara eksplisit berdasarkan studi kasus nyata dari dokumen (Balai Pelestarian Cagar Budaya Jawa Timur dan Pemerintah Desa Gumelem Wetan). Anda tinggal menyalin seluruh teks di dalam kotak di bawah ini dan menempelkannya langsung ke ChatGPT.  

Markdown

```
[Peran] 
Kamu adalah Product Manager Senior untuk produk Mobile/Web berfitur AI.

[Tugas] 
Susun DRAF PRD ringkas untuk "Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI" berdasarkan kasus berikut.

[Konteks]
  Problem statement : Pengelolaan arsip surat masuk dan administrasi kependudukan di instansi masih dilakukan secara manual/pembukuan. Hal ini memicu kesulitan pencarian dokumen, keterlambatan distribusi informasi, keterlambatan pelayanan publik, risiko kehilangan data, serta potensi salah kategorisasi surat yang menurunkan efisiensi birokrasi.
  
  Target user       : 
  - Petugas Kesekretariatan / Tata Usaha Instansi
  - Perangkat Desa / Admin Kelurahan
  - Masyarakat / Warga Penerima Layanan

  Stakeholder lain    :
  - Pimpinan Instansi / Kepala Desa (Supervision & Reporting)
  - Tim IT / Administrator Sistem

  Persona ringkas     : 
  - "Staf Admin Kesekretariatan" yang membutuhkan cara cepat mengklasifikasikan puluhan surat masuk harian tanpa harus membaca/memilah manual satu per satu.
  - "Perangkat Desa" yang membutuhkan sistem pencatatan data kependudukan terstruktur dan pembuatan surat keterangan otomatis tanpa mengetik ulang format dari awal.

  Bukti riset         : 
  - [Fakta 1] Penelitian di Balai Pelestarian Cagar Budaya Jawa Timur menunjukkan pengelolaan arsip manual memicu kendala pencarian dokumen dan keterlambatan distribusi. Implementasi klasifikasi otomatis berbasis K-NN (TF-IDF & Cosine Similarity, K=14) menghasilkan akurasi 80% pada 60 data uji (50 training, 10 testing). Terjadi kesalahan klasifikasi pada dokumen bernuansa ambigu/istilah tumpang tindih.
  - [Fakta 2] Penelitian di Desa Gumelem Wetan menunjukkan pengolahan data kependudukan (pencatatan, kelahiran, kematian, pindah) masih bersifat pembukuan manual sehingga mengurangi efektivitas. Pengujian usability sistem terotomatisasi mencapai tingkat kelayakan 82,125% (Learnability 84%, Flexibility 77%, Effectiveness 82%, Attitude 85,5%) dan pengujian Black-Box berjalan 100% berhasil.

  Platform & stack    : Website — PHP, MySQL, JavaScript (Frontend & Backend Stack)

  Fitur AI inti       : Auto-Classification Surat Masuk (Text Mining dengan Preprocessing: Tokenisasi, Stopword Removal, Stemming Nazief & Adriani; Extraction: TF-IDF; Similarity: Cosine Similarity; Model: K-Nearest Neighbor / K-NN dengan K=14) untuk mengategorikan surat secara otomatis ke kelas: Instansi, Lembaga, Masyarakat, dan Pribadi.

  Konstrain           : Prototype 1 semester; data latih & komputasi AI terbatas (50-100 data latih awal); algoritma terbatas pada model ringan berbasis teks (KNN) tanpa GPU berbiaya tinggi; tidak ada validasi AI otomatis secara real-time.

[Format output]
  1) Ringkasan eksekutif;
  2) Problem statement & bukti (pisahkan fakta vs asumsi);
  3) Target user & stakeholder (tabel peran–kebutuhan–pengaruh);
  4) Value proposition: pain yang dikurangi, gain yang diciptakan, mengapa fitur AI bukan gimmick;
  5) Tujuan produk & KPI terukur (+ cara mengukurnya);
  6) Scope fitur 3 bulan: tabel MoSCoW (fitur AI bertanda ★);
  7) Non-goals eksplisit;
  8) Asumsi & risiko utama + mitigasi.

[Aturan]
  - Hanya gunakan data pada [Konteks]; bila ada informasi pendukung yang kurang, tulis [ASUMSI-XX] lalu lanjutkan secara logis.
  - JANGAN menulis solusi teknis/arsitektur tingkat tinggi/rendah (seperti kodingan rinci, DFD/ERD mendalam, atau arsitektur server) karena itu urusan SRS/HLD/LLD.
  - Gunakan Bahasa Indonesia baku dan format Markdown yang rapi.

```