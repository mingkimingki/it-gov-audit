# Rencana Revisi 01 Dokumen Tata Kelola EDM05 (COBIT 2019)

> Status: **tahap 1–6 selesai; tahap 7 (commit) menunggu permintaan peneliti**. Setiap tahap pada bagian 9 dikerjakan setelah peneliti menyetujuinya.

## 1. Tujuan

1. Memindahkan dokumen tata kelola EDM05 (Tugas 2) dari COBIT 5 ke **COBIT 2019**, agar sama dengan kerangka yang dipakai dalam Rencana Audit (Tugas 3) dan Laporan Hasil Audit (Tugas 4).
2. Memasukkan perbaikan yang direkomendasikan Laporan Hasil Audit LHA-EDM05/01/I/2027 (sub-bab 5.3, rekomendasi R2–R10).

Susunan dokumen tetap sama dengan Tugas 2 dan contoh dosen: Introduction, Mapping Controls, Mapping Documents, lalu lampiran Pedoman, Panduan, Kebijakan, Prosedur, dan Formulir. COBIT 2019 tidak menentukan format dokumen, sehingga yang berubah hanya isinya.

## 2. Sumber

| Sumber | Dipakai untuk |
|---|---|
| `tugas2/draf/` | Naskah dasar (Revisi 00). Hanya disalin; folder tugas2 tidak diubah |
| `tugas3/draf/00-ruang-lingkup.md` | *Goals cascade* COBIT 2019 (EG → AG → EDM05), jumlah aktivitas per praktik, dan RACI COBIT 2019 beserta pemetaan jabatan |
| `tugas3/draf/02-checklist-audit.md` | Rumusan 11 aktivitas EDM05 COBIT 2019 dan tingkat kapabilitas tiap aktivitas |
| `tugas4/laporan-audit/draf/04-temuan-audit.md` dan `05-rekomendasi.md` | Temuan T1–T6, rekomendasi R1–R12, dan daftar perubahan dokumen (sub-bab 5.3) |

## 3. Struktur Folder

```
tugas4/tata-kelola-revisi-01/
├── RENCANA-REVISI-01.md        (berkas ini)
├── draf/                       salinan tugas2/draf yang direvisi
│   ├── 00-profil-studi-kasus.md
│   ├── 01-introduction.md
│   ├── 02-mapping-controls.md
│   ├── 03-mapping-documents.md
│   ├── appendix/ (pedoman, panduan, kebijakan, prosedur, formulir)
│   └── gambar/  (salinan gambar Tugas 2; diagram alir yang berubah digambar ulang)
├── tools/
│   ├── build_docx.py           salinan tugas2/tools/build_docx.py (sampul, jalur, histori revisi)
│   └── diagram.py              salinan tugas2/tools/diagram.py (diagram alir PS-01 s.d. PS-05)
└── hasil/
    └── Dokumen Tata Kelola EDM05 Revisi 01 - Stasiun Meteorologi Nusantara Jaya.docx
```

## 4. Konversi Nomor Aktivitas COBIT 5 → COBIT 2019

COBIT 2019 menambahkan satu aktivitas di awal EDM05.01, sehingga nomor aktivitas EDM05.01 bergeser. EDM05.02 dan EDM05.03 tetap.

| COBIT 5 (Tugas 2) | COBIT 2019 (Revisi 01) | Aktivitas | Tingkat kapabilitas |
|---|---|---|---|
| — | **EDM05.01.1** | Mengidentifikasi seluruh stakeholder I&T yang relevan dan mengelompokkan stakeholder yang kebutuhannya serupa (**baru**) | 2 |
| EDM05.01.1 | EDM05.01.2 | Menilai kebutuhan pelaporan wajib | 2 |
| EDM05.01.2 | EDM05.01.3 | Menilai kebutuhan komunikasi dan pelaporan stakeholder lain | 2 |
| EDM05.01.3 | EDM05.01.4 | Memelihara prinsip komunikasi (format, saluran, *sign-off*) | 3 |
| EDM05.02.1–4 | EDM05.02.1–4 | Strategi komunikasi; mekanisme kriteria laporan; validasi dan persetujuan; eskalasi | 2, 2, 2, 3 |
| EDM05.03.1–3 | EDM05.03.1–3 | Penilaian akurasi laporan; penilaian komunikasi; pemenuhan kebutuhan stakeholder | 4, 4, 4 |

Jumlah aktivitas berubah dari 10 menjadi 11.

## 5. Bagian A – Penyesuaian ke COBIT 2019

| No. | Berkas / bagian | Perubahan |
|---|---|---|
| A1 | Sampul (`tools/build_docx.py`) | "Dokumen Tata Kelola Proses TI untuk Memastikan Keterlibatan Stakeholder Berdasarkan COBIT 2019"; "EDM05 – *Ensured Stakeholder Engagement*"; daftar anggota kelompok, program studi, dan universitas seperti Tugas 3/4; keterangan "Rilis 00 Revisi 01"; placeholder "Mata Kuliah: ……" dihapus |
| A2 | `01-introduction.md` | Judul proses diganti ke nama COBIT 2019. Deskripsi dan *purpose* disesuaikan dengan rumusan COBIT 2019. Bagian *IT-Related Goal* diganti dengan *Enterprise Goal* (EG07, EG03, EG11) dan *Alignment Goal* (AG10, AG11) beserta metriknya, ditambah catatan bahwa Alignment Goal COBIT 2019 menggantikan IT-Related Goal COBIT 5. Nama ketiga sub-proses diganti ke COBIT 2019 |
| A3 | `02-mapping-controls.md` | EDM05.01 menjadi 4 aktivitas (aktivitas baru 1.1 berjenis kontrol *Preventive*; aktivitas lama dinomori ulang menjadi 1.2–1.4). Ditambah kolom **Tingkat Kapabilitas**. Ringkasan kontrol menjadi 7 *Preventive*, 3 *Detective*, dan 1 *Corrective* |
| A4 | `03-mapping-documents.md` | Pemetaan aktivitas ke dokumen memakai nomor COBIT 2019 (aktivitas 1.1 dipetakan ke KE-EDM05-01, PS-EDM05-01, dan FM-EDM05-01). "Keluaran COBIT 5" diganti "Keluaran COBIT 2019" |
| A5 | `appendix/pedoman.md` | PE-EDM05-01: dasar penyusunan COBIT 2019. PE-EDM05-02: acuan diganti ke *COBIT 2019 Framework: Introduction and Methodology* dan *Governance and Management Objectives*. PE-EDM05-03: tujuan diturunkan dari *goals cascade* COBIT 2019. PE-EDM05-04: daftar 11 aktivitas. Daftar istilah: COBIT 2019, *Enterprise Goal*, *Alignment Goal*, tingkat kapabilitas |
| A6 | `appendix/panduan.md` | Nama panduan disesuaikan. Bagian RACI memakai peran COBIT 2019 (*Board* = A; *Executive Committee*, CEO, CRO, CIO = R) dengan pemetaan jabatan dari Tugas 3, yaitu KS, KSTU dan para Ketua Tim, MM, dan KTT. Ditambah tabel RACI per praktik dari Tugas 3 |
| A7 | `appendix/kebijakan.md` | Tanda [EDM05.01.x] dinomori ulang sesuai bagian 4. Kewajiban EDM05.01.1 (identifikasi dan pengelompokan stakeholder) digabung ke butir 2 KE-EDM05-01, tanpa mengubah nomor butir (keputusan D7) |
| A8 | `appendix/prosedur.md` | "Standar Acuan" keenam prosedur diganti dari "COBIT 5 …" ke "COBIT 2019 EDM05.xx aktivitas …" dengan nomor baru |

## 6. Bagian B – Perubahan dari Hasil Audit

| No. | Dokumen | Perubahan | Rekomendasi |
|---|---|---|---|
| B1 | KE-EDM05-01 | Butir 3: pemicu peninjauan (instruksi BMNas Pusat, perubahan peraturan, atau perubahan LOCA; paling lambat 14 hari kerja). Butir baru: Plh menyetujui laporan saat Kepala Stasiun berhalangan. Butir 5: data yang dikirim susulan setelah gangguan pulih dilaporkan terpisah dan tidak dihitung sebagai data terkirim tepat waktu. Butir 10: seluruh gangguan, termasuk gangguan ringan, wajib dicatat di FM-EDM05-04 | R2, R5, R6, R8 |
| B2 | KE-EDM05-02 | Butir 2: bukti penerimaan mencatat nama penerima dan jam konfirmasi. Butir 6: revisi LOCA menjadi pemicu pemutakhiran FM-EDM05-02 dan daftar kontak di meja dinas jaga | R3, R4 |
| B3 | KE-EDM05-03 | Butir 1: audit internal pelaporan dan komunikasi dijadwalkan tetap setiap Juni dan Desember | R10 |
| B4 | PS-EDM05-01 | Aktivitas baru: mengidentifikasi dan mengelompokkan stakeholder (COBIT 2019 EDM05.01.1). Aktivitas 1 ditambah pemicu peninjauan dan batas 14 hari kerja | A, R2 |
| B5 | PS-EDM05-02 | Aktivitas baru: memutakhirkan FM-EDM05-02 dan daftar kontak di meja dinas jaga setiap kali LOCA direvisi | R3 |
| B6 | PS-EDM05-03 | Aktivitas 4: validasi wajib dengan hitung ulang dan kertas kerja terlampir. Aktivitas 6: Plh bila Kepala Stasiun berhalangan | R5, R6 |
| B7 | PS-EDM05-04 | Aktivitas baru: latihan eskalasi triwulanan dan pembekalan Observer baru sebelum dinas jaga mandiri; kartu tindakan cepat di meja dinas jaga. Aktivitas 7 dan 10: semua gangguan dicatat, dan KTT mencocokkan *logbook* dengan FM-EDM05-04 setiap bulan | R7, R8 |
| B8 | PS-EDM05-05 | Aktivitas 1: jadwal tetap Juni dan Desember | R10 |
| B9 | FM-EDM05-02 | Kolom tanggal pemutakhiran kontak; acuan diisi nomor dan tanggal LOCA yang berlaku | R3 |
| B10 | FM-EDM05-03 | Bagian C: kolom Plh. Bagian B: daftar lampiran kertas kerja hitung ulang | R5, R6 |
| B11 | Diagram alir | PS-EDM05-01, 02, 03, 04, dan 05 digambar ulang dengan `tools/diagram.py` | — |
| B13 | PE-EDM05-05 | Kalender kegiatan: audit internal semester I pada Juni dan semester II pada Desember (keputusan D8) | R10 |
| B12 | Lembar pengesahan dan histori perubahan | Setiap dokumen yang berubah diberi Revisi 01, dan tabel Histori Perubahan Dokumen diisi (rilis, revisi, halaman, T/M/X, deskripsi). Dokumen yang tidak berubah isinya tetap Revisi 00 | — |

R9 (notifikasi otomatis MetSoft V2), R11 (verifikasi tindakan korektif), dan R12 (survei kepuasan) adalah tindakan pelaksanaan, bukan perubahan dokumen, sehingga tidak dimasukkan.

## 7. Ketidakkonsistenan yang Ditemukan

Saat menyusun rencana ini ditemukan dua ketidakcocokan antara **Laporan Hasil Audit (Tugas 4)** dan **dokumen Tugas 2**. Keduanya berasal dari laporan audit, bukan dari dokumen tata kelola.

| No. | Hal | Dokumen Tugas 2 | Laporan Hasil Audit | Usulan |
|---|---|---|---|---|
| K1 | Batas pengiriman Laporan Teknisi | Tanggal **5** bulan berikutnya (FM-EDM05-01 baris 3; PE-EDM05-05 kalender kegiatan) | Tanggal **10** (Lampiran B, T3, Bab 3) | Laporan audit disesuaikan ke tanggal 5. Tanggal kirim di Lampiran B diubah agar rekap tetap 11 dari 12 tepat waktu, dan Laporan Agustus tetap terlambat 2 hari (dikirim 7 September) |
| K2 | Dasar perhitungan ketersediaan data | Ketersediaan data AWOS **per menit** (FM-EDM05-03 Bagian B: 44.640 data menit per bulan) | Lampiran A menghitung **METAR setiap 30 menit** (48 data per hari) | Lampiran A dihitung ulang per menit agar sama dengan FM-EDM05-03, dengan selisih Juli tetap 1,6 poin. Atau Lampiran A diberi judul "ketepatan waktu data METAR" dan FM-EDM05-01 baris 1 dijadikan acuannya |

**Status: K1 dan K2 telah diperbaiki pada tahap 2 (14 Desember 2026).**

- K1: batas Laporan Teknisi menjadi tanggal 5 (Lampiran B, T3). Tanggal kirim di Lampiran B digeser; rekap tetap 11 dari 12 tepat waktu dan 10 dari 12 lengkap. Dinas luar Kepala Stasiun diubah menjadi 5–8 Januari 2027 agar persetujuan Laporan Desember (4 Januari 2027) tidak bentrok, dan observasi validasi Laporan Desember dipindah ke 4 Januari 2027.
- K2: Lampiran A dihitung per menit (1.440 data per hari). Selisih Juli tetap 1,6 poin, berasal dari 720 data menit yang dikirim susulan setelah server lokal olah data pulih tetapi dihitung sebagai tepat waktu. Rumusan "data jalur cadangan" di Bab 3, T3, R6, dan sub-bab 5.3 diganti menjadi "data yang dikirim susulan".

## 8. Keputusan

| No. | Keputusan | Hasil (seluruh usulan bawaan disetujui peneliti, 14 Desember 2026) |
|---|---|---|
| D1 | Tanggal terbit Revisi 01 | 26 Februari 2027 (sebelum target R2 dan R5, yaitu 28 Februari 2027) |
| D2 | Judul bagian tujuan di Introduction | Istilah COBIT 2019 (*Enterprise Goal* dan *Alignment Goal*), ditambah catatan padanannya dengan IT-Related Goal COBIT 5 |
| D3 | Bukti penerimaan di *logbook* dinas jaga | Diatur di KE-EDM05-02 butir 2, tanpa formulir baru |
| D4 | Sub-bab 5.3 laporan audit, baris "*Logbook* dinas jaga" | Diganti menjadi "KE-EDM05-02 butir 2" agar sama dengan D3 |
| D5 | Ketidakkonsistenan K1 dan K2 | Diperbaiki di laporan audit sesuai usulan bagian 7 |
| D6 | Profil studi kasus (`00-profil-studi-kasus.md`) | Disalin tanpa perubahan |

## 9. Urutan Pengerjaan dan Titik Konfirmasi

| Tahap | Pekerjaan | Berkas yang dibuat atau diubah | Konfirmasi |
|---|---|---|---|
| 1 | Keputusan D1–D6 | — | **Selesai** (disetujui) |
| 2 | Perbaikan K1, K2, dan D4 di laporan audit, lalu build ulang laporan | `tugas4/laporan-audit/draf/*.md`, `hasil/*` | **Selesai** |
| 3 | Menyalin `tugas2/draf` dan `tugas2/tools` ke folder ini | `draf/`, `tools/` | **Selesai** |
| 4 | Bagian A (penyesuaian COBIT 2019) | `draf/*.md`, `tools/build_docx.py` | **Selesai** |
| 5 | Bagian B (perubahan hasil audit) dan diagram alir | `draf/appendix/*.md`, `draf/histori-revisi-01.md`, `tools/diagram.py`, `tools/build_docx.py`, `draf/gambar/*.png` | **Selesai** |
| 6 | Build dokumen dan pemeriksaan tampilan | `hasil/*.docx`, `tools/build_docx.py` | **Selesai** |
| 7 | Commit (bila diminta) | — | Atas permintaan peneliti |

## 10. Catatan Pelaksanaan

### Tahap 4 (14 Desember 2026)

1. A1–A6 dan A8 dikerjakan sesuai bagian 5. Teks header halaman dipendekkan menjadi "Dokumen Tata Kelola EDM05 Revisi 01 – …" agar nomor halaman tidak turun ke baris kedua.
2. A7 baru dikerjakan sebagian: tanda [EDM05.01.x] di KE-EDM05-01 dan KE-EDM05-02 sudah dinomori ulang (01.1→01.2, 01.2→01.3, 01.3→01.4). Butir baru untuk EDM05.01.1 belum ditambahkan, karena menyisipkan butir akan menggeser nomor butir 1–10 KE-EDM05-01 yang dirujuk oleh prosedur dan bagian B. Cara penambahannya menunggu keputusan D7.
3. Build uji ke folder sementara berhasil (86 halaman). Folder `hasil/` belum dibuat.
4. Temuan untuk tahap 5: kalender kegiatan di PE-EDM05-05 masih menjadwalkan audit internal pada Januari (semester II) dan Juli (semester I). Agar sesuai B3 dan B8 (jadwal tetap Juni dan Desember), kalender ini perlu ikut diubah. Perubahan ini belum tercantum di bagian 6.

### Keputusan tambahan

| No. | Keputusan | Pilihan |
|---|---|---|
| D7 | Cara menambahkan butir EDM05.01.1 di KE-EDM05-01 | (a) Digabung ke butir 2 tanpa mengubah nomor (butir 2 diberi tanda [EDM05.01.1] dan [EDM05.01.3]); (b) disisipkan sebagai butir 1A; (c) butir baru 1 dengan penomoran ulang butir 1–10 menjadi 2–11 serta pembaruan semua rujukan |
| D8 | Kalender PE-EDM05-05 diubah menjadi audit internal Juni dan Desember (ditambahkan ke bagian B) | Ya / Tidak |

Keputusan peneliti (14 Desember 2026): **D7 = (a)**, digabung ke butir 2; **D8 = Ya**, dicatat sebagai butir B13 dan dikerjakan pada tahap 5.

| No. | Keputusan | Hasil |
|---|---|---|
| D9 | Penyamaran nama mitra nyata | "AirNav Indonesia" diganti sebutan umum "Unit ATS" (*air traffic service*). Nama sistem, regulator, dan peraturan tidak diubah. Penggantian dilakukan di folder tugas4 saja; tugas2 dan tugas3 tidak diubah |

Keputusan peneliti (14 Desember 2026): **D9 disetujui**. Karena D9, profil studi kasus tidak lagi disalin tanpa perubahan (D6): dua sebutan AirNav Indonesia di profil ikut diganti.

### Tahap 4a (14 Desember 2026)

1. Sebanyak 19 sebutan "AirNav Indonesia" diganti di 7 berkas. Di laporan audit: `01-pendahuluan.md` (3) dan `02-pelaksanaan-audit.md` (1). Di revisi 01: `00-profil-studi-kasus.md` (2), `02-mapping-controls.md` (2), `pedoman.md` (6), `kebijakan.md` (1), dan `prosedur.md` (4).
2. Pola penggantiannya: "Unit ATS AirNav Indonesia" → "Unit ATS"; "AirNav Indonesia" → "Unit ATS". Definisi istilah Unit ATS di PE-EDM05-06 menjadi "Unit pelayanan lalu lintas penerbangan (*air traffic service*) di bandara (Tower/APP)".
3. Diagram tidak memuat nama AirNav, sehingga gambar tidak dibuat ulang.
4. Penyamaran ini dicatat di histori perubahan dokumen pada tahap 5 (B12).

### Tahap 5 (14 Desember 2026)

1. B1–B10 dan B13 dikerjakan di `kebijakan.md`, `prosedur.md`, `formulir.md`, dan `pedoman.md`. Lembar pengesahan seluruh PE, PA, KE, dan PS diubah menjadi Revisi 01.
2. Nomor butir kebijakan tidak bergeser, mengikuti cara D7. Ketentuan Plh (B1) digabung ke butir 6 KE-EDM05-01 (persetujuan), bukan butir baru. Pemicu revisi LOCA (B2) ditambahkan di butir 6 KE-EDM05-02 dengan batas 14 hari kerja, sama dengan R2.
3. Batas 14 hari kerja pada R2 dimaknai sebagai batas **disposisi** untuk menjalankan PS-EDM05-01, sesuai rumusan T1 di laporan audit.
4. Penomoran aktivitas prosedur:
   - PS-EDM05-01: aktivitas baru 3 (identifikasi dan pengelompokan stakeholder), sehingga aktivitas lama 3–8 menjadi 4–9.
   - PS-EDM05-02: aktivitas baru 10 (pemutakhiran daftar kontak di meja dinas jaga oleh KTO).
   - PS-EDM05-04: pembekalan, latihan triwulanan, dan kartu tindakan cepat ditulis sebagai tabel "Kesiapan Eskalasi" K1–K3 karena bersifat berkala dan bukan bagian dari alur penanganan gangguan. Pencocokan bulanan *logbook* dengan FM-EDM05-04 menjadi aktivitas 10, dan aktivitas arsip lama 10 menjadi 11.
   - PS-EDM05-03 dan PS-EDM05-05: nomor tetap.
   - Tidak ada dokumen Revisi 01 lain yang merujuk nomor aktivitas prosedur.
5. Pedoman PE-EDM05-06 mendapat istilah baru: kartu tindakan cepat, data susulan, kertas kerja hitung ulang, dan Plh.
6. Contoh isian FM-EDM05-02 memakai periode 2027 dan tanggal pemutakhiran kontak 12 Februari 2027 (sebelum target R3, 15 Februari 2027).
7. B11: diagram alir PS-EDM05-01 s.d. 05 digambar ulang. Pada PS-EDM05-04, kotak aktivitas 5 dan 6 digabung ("5–6") agar tinggi gambar tetap muat di halaman landscape.
8. B12: isi tabel Histori Perubahan Dokumen ditulis di `draf/histori-revisi-01.md`, termasuk penyeragaman sebutan Unit ATS (D9). `tools/build_docx.py` diubah agar:
   - menambahkan baris penerbitan awal (00/00) otomatis;
   - mengambil isi histori dan nomor revisi kop dari berkas tersebut (FM-EDM05-02 dan 03 Revisi 01; FM-EDM05-01, 04, 05, 06 tetap Revisi 00);
   - mengisi kolom Halaman dengan field PAGEREF ke bookmark di awal bagian bernomor;
   - menghentikan build bila nomor revisi di lembar pengesahan berbeda dengan histori.
9. Build uji ke scratchpad berhasil: 92 halaman, 32 rujukan halaman semuanya punya tujuan. Folder `hasil/` belum dibuat (tahap 6).

### Tahap 6 (14 Desember 2026)

1. Dokumen dibangun ke `hasil/Dokumen Tata Kelola EDM05 Revisi 01 - Stasiun Meteorologi Nusantara Jaya.docx` (92 halaman saat diekspor dengan LibreOffice; Tugas 2: 84 halaman).
2. Pemeriksaan tampilan seluruh halaman melalui PDF uji di scratchpad. Daftar isi dan 38 rujukan halaman di tabel histori menunjuk ke halaman yang benar.
3. Perbaikan tata letak di `tools/build_docx.py`:
   - kolom Halaman pada tabel histori diberi gaya paragraf berukuran sama dengan isi tabel, karena LibreOffice menampilkan field PAGEREF dengan ukuran huruf gaya paragraf;
   - baris "Sumber:" setelah tabel kecil (tabel Sub-Proses di Introduction) tidak lagi terlempar sendirian ke halaman berikutnya: judul tabel diberi pindah halaman dan tabelnya diberi *keep with next*.
4. Halaman yang isinya sedikit (halaman "File Terkait" setelah diagram alir dan tanda tangan FM-EDM05-01) mengikuti pola dokumen Tugas 2 dan tidak diubah.
5. Saat dibuka di Word, dokumen meminta pembaruan field; pilih "Yes" agar daftar isi dan nomor halaman histori terisi.
