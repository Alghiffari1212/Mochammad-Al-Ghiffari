# PROMPT LOG & EVALUASI — PERTEMUAN 05 (LKP-PTM-05)

## Sistem E-Arsip Digital & Administrasi Terintegrasi Berbasis AI

**Topik:** Desain REST API (OpenAPI 3.0), Kontrak Data (Pydantic v2), dan Pemodelan Database (ERD)  
**Dokumen Terkait:** `openapi.yaml`, `erd.md`, `models.py`, `api-contract.md`  
**Tanggal:** 14 Desember 2026

---

## 1. Log Eksekusi Prompt AI (Isian Bagian F LKP-PTM-05)

| No | Target Prompt | Alat AI & Versi | Ringkasan Prompt | Kualitas Output (1–5) | Revisi Manual yang Dilakukan Tim |
| :-: | :--- | :--- | :--- | :---: | :--- |
| 1 | **D.1 Draft Spesifikasi OpenAPI 3.0** (`openapi.yaml`) | Gemini 3 Flash | Menyusun spesifikasi OpenAPI 3.0 lengkap dari LLD PTM-04 dan 31 User Stories *Must Have* untuk sistem E-Arsip & Administrasi Desa berbasis AI (K-NN $K=14$), termasuk tag `AI`, jalur *fallback*, dan kode respons lengkap. | 4 | Menyeragamkan seluruh nama *path* menjadi *noun* jamak bahasa Inggris (`/incoming-mails`, `/citizens`, `/certificates`), menambahkan kode `409 Conflict` untuk duplikasi NIK & nomor surat (`FR-PDD-07`, `FR-PDD-08`), serta memastikan `password_hash` tidak muncul di `UserPublic`. |
| 2 | **D.2 Draft ERD + Skema Pydantic** (`erd.md` & `models.py`) | Gemini 3 Flash | Menurunkan `components/schemas` hasil revisi OpenAPI dan skema tabel LLD menjadi diagram ERD Mermaid 7 tabel beserta skema validasi Pydantic v2 (`models.py`) lengkap dengan constraint bisnis dan tabel pemetaan entitas-endpoint. | 5 | Memverifikasi kesesuaian tipe data antara ERD dan `models.py` (`date` vs `datetime`, `CHAR(16)` untuk NIK/KK), menambahkan `@field_validator` pada `nik` (16 digit) dan `confidence_score` ($0.0\text{--}1.0$), serta menyelaraskan enum `FallbackReason`. |
| 3 | **Iterasi Lanjutan & Kontrak API** (`api-contract.md`) | Gemini 3 Flash | Menyusun dokumentasi keputusan desain REST API dalam Bahasa Indonesia serta memetakan seluruh 14 *endpoint* ke ID `FR` dan `User Story` untuk menjamin keterlacakan penuh. | 5 | Melakukan pengecekan silang seluruh ID `FR-AUTH`, `FR-SRT`, `FR-AI`, `FR-VER`, `FR-PDD`, `FR-SK*`, dan `NFR` agar tidak ada kebutuhan yang terlewat maupun fitur baru di luar SRS. |

---

## 2. Catatan Iterasi & Revisi Prompt AI (Isian Bagian E.2 LKP-PTM-05)

| Tahap Prompt | Masalah / Gap pada Output Awal | Revisi / Perbaikan Manual yang Diterapkan |
| :--- | :--- | :--- |
| **D.1 OpenAPI (`openapi.yaml`)** | Penamaan *path* pada LLD PTM-04 masih menggunakan istilah campuran Indonesia (`POST /api/surat-masuk`, `POST /api/penduduk`) dan belum memisahkan *endpoint* inferensi AI mandiri untuk pengujian unit. | Mengubah seluruh *path* menjadi *noun* jamak berbahasa Inggris (`/api/v1/incoming-mails`, `/api/v1/citizens`, `/api/v1/certificates`) serta menambahkan endpoint khusus `POST /api/v1/predictions/classify` bertag `AI` lengkap dengan skema `is_fallback` dan `fallback_reason`. |
| **D.2 ERD & Skema (`erd.md` & `models.py`)** | Tabel `DATASET_LATIH` belum memiliki relasi eksplisit ke `SURAT_MASUK` sehingga berpotensi menimbulkan pertanyaan saat review ERD, dan validator panjang digit NIK perlu diperketat. | Menambahkan catatan arsitektural bahwa `DATASET_LATIH` berperan sebagai korpus referensi vektorisasi *read-only* (`[ASUMSI-01]`), serta menambahkan validator regex `^[0-9]{16}$` pada field `nik` dan `no_kk` di `models.py`. |

---

## 3. Daftar Asumsi yang Ditandai `[ASUMSI-XX]` & Verifikasi Tim (Isian Bagian E.3 LKP-PTM-05)

| Kode Asumsi | Isi Asumsi (Apa yang Diasumsikan dalam Rancangan) | Status Verifikasi Tim | Keterangan / Tindak Lanjut |
| :--- | :--- | :---: | :--- |
| **`[ASUMSI-01]`** | Tabel `DATASET_LATIH` berdiri secara mandiri sebagai tabel korpus terlabel (50–100 data awal sesuai `ASUMSI-04` di PRD) yang dibaca secara *read-only* oleh layanan K-NN tanpa kolom *Foreign Key* pada `SURAT_MASUK`. | **Benar** | Disetujui karena klasifikasi K-NN menghitung kemiripan terhadap seluruh korpus aktif, bukan merujuk pada satu baris data latih tunggal. |
| **`[ASUMSI-02]`** | Autentikasi sesi REST API menggunakan mekanisme `BearerAuth` (JWT/Session Token) untuk membawa informasi `user_id` dan `role` pada setiap permintaan *endpoint* terproteksi (`NFR-SEC-01`, `NFR-SEC-02`). | **Benar** | Disetujui agar spesifikasi OpenAPI 3.0 bersifat standar dan dapat diuji langsung melalui Swagger UI. |
| **`[ASUMSI-03]`** | Data spesifik per jenis surat keterangan (seperti nama bayi pada `SKL`, penyebab wafat pada `SKM`, atau alamat tujuan pada `SKP`) disimpan dalam kolom bertipe `JSON` (`data_tambahan`) pada tabel `SURAT_KETERANGAN`. | **Benar** | Disetujui untuk menghindari pembuatan 4 tabel terpisah yang strukturnya sangat mirip dalam batas waktu prototype 1 semester. |

---

## 4. Checklist Validasi Kualitas & Keterlacakan

* [x] Seluruh 31 *User Story* dan `FR` berprioritas **Must Have** pada `srs.md` terlayani oleh 14 *endpoint* di `openapi.yaml`.
* [x] Endpoint AI memiliki tag `AI` dan kontrak *graceful fallback* terdefinisi (`is_fallback`, `fallback_reason`, batas waktu $\le 5000\text{ ms}$).
* [x] Seluruh field pada `models.py` (Pydantic v2) sinkron dengan `components/schemas` di `openapi.yaml` dan entitas di `erd.md`.
* [x] Tidak ada field sensitif (`password_hash`) yang terekspos pada skema respons API.
* [x] Constraint bisnis (`UNIQUE` pada `nik`, `username`, `nomor_surat`; `ENUM` pada `role`, `kategori`, `jenis_surat`; rentang `0.0–1.0` pada `confidence_score`) terdefinisi di `erd.md` dan `models.py`.

---

## 5. Deklarasi Integritas Akademik & Penggunaan AI

> *"Kami memahami seluruh isi tugas ini, mengerjakan secara mandiri sesuai panduan, dan menggunakan AI sebagai alat bantu yang dideklarasikan secara jujur."*
>
> * **Alat AI yang Digunakan:** Google Gemini (Gemini 3 Flash) sebagai *co-pilot* penyusunan draf spesifikasi OpenAPI 3.0, diagram ERD Mermaid, dan skema Pydantic v2.
> * **Verifikasi Manual:** Seluruh ID kebutuhan (`FR`, `NFR`, `US`, `BR`), tipe data, dan aturan bisnis telah diperiksa dan divalidasi secara manual terhadap dokumen `prd.md`, `srs.md`, `user-stories.md`, `hld.md`, dan `lld-awal.md`.
