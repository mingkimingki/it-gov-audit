# Histori Perubahan Revisi 01

Berkas ini menjadi sumber tabel **Histori Perubahan Dokumen** pada setiap dokumen terkendali dan sumber nomor revisi pada kop dokumen. Berkas ini dibaca oleh `tools/build_docx.py` dan tidak dicetak sebagai bab tersendiri.

Aturan pengisian:

- Baris penerbitan awal (Rilis 00, Revisi 00) ditambahkan otomatis oleh `build_docx.py` untuk setiap dokumen.
- Kolom Halaman berisi nomor bagian dokumen yang diubah, misalnya `§3`. Saat dokumen dibangun, nomor bagian diganti dengan nomor halaman tempat bagian tersebut dimulai. Isi lain, misalnya `Seluruh` atau `–`, dicetak apa adanya.
- T = penambahan, M = modifikasi, X = penghapusan.
- Rujukan R1–R12 mengacu pada Laporan Hasil Audit EDM05 No. LHA-EDM05/01/I/2027.
- Formulir tidak memiliki tabel histori; barisnya hanya dipakai untuk nomor revisi pada kop formulir.

| Dokumen | Rilis | Revisi | Halaman | T/M/X | Deskripsi |
|---|---|---|---|---|---|
| PE-EDM05-01 | 00 | 01 | §1 | M | Latar belakang disesuaikan dengan COBIT 2019 dan menyebut dasar Revisi 01 (Laporan Hasil Audit EDM05 No. LHA-EDM05/01/I/2027); sebutan penyelenggara pelayanan lalu lintas penerbangan diseragamkan menjadi Unit ATS |
| PE-EDM05-02 | 00 | 01 | §1 | M | Sebutan pihak dalam LOCA diseragamkan menjadi Unit ATS |
| PE-EDM05-02 | 00 | 01 | §2 | M | Acuan COBIT 5 diganti *COBIT 2019 Framework: Introduction and Methodology* dan *Governance and Management Objectives* (EDM05 *Ensured Stakeholder Engagement*) |
| PE-EDM05-03 | 00 | 01 | §1 | M | Tujuan dan indikator diturunkan dari *goals cascade* COBIT 2019: *enterprise goal* EG07, EG03, EG11 dan *alignment goal* AG10, AG11 |
| PE-EDM05-04 | 00 | 01 | §1 | M | Sebutan stakeholder diseragamkan menjadi Unit ATS |
| PE-EDM05-04 | 00 | 01 | §2 | M | Sub-proses dan aktivitas disesuaikan dengan COBIT 2019: 11 aktivitas beserta tingkat kapabilitas, termasuk aktivitas baru EDM05.01.1 |
| PE-EDM05-05 | 00 | 01 | §2 | M | Kalender kegiatan: audit internal ditetapkan bulan Juni dan Desember; ditambah pencocokan *logbook* bulanan, latihan eskalasi triwulanan, dan peninjauan karena pemicu paling lambat 14 hari kerja (R2, R3, R7, R8, R10) |
| PE-EDM05-06 | 00 | 01 | §1 | M | Definisi Unit ATS diubah menjadi unit pelayanan lalu lintas penerbangan (*air traffic service*) di bandara |
| PE-EDM05-06 | 00 | 01 | §1 | T | Istilah kartu tindakan cepat, data susulan, dan kertas kerja hitung ulang (R6, R7) |
| PE-EDM05-06 | 00 | 01 | §2 | M | Istilah COBIT 5 diganti istilah COBIT 2019: COBIT 2019, I&T, *enterprise goal*, *alignment goal*, *goals cascade*, dan tingkat kapabilitas |
| PE-EDM05-06 | 00 | 01 | §2 | T | Istilah Plh (R5) |
| PA-EDM05 | 00 | 01 | Seluruh | M | Judul menjadi Panduan Memastikan Keterlibatan Stakeholder, sesuai nama proses COBIT 2019 EDM05 *Ensured Stakeholder Engagement* |
| PA-EDM05 | 00 | 01 | §1 | M | Deskripsi proses disesuaikan dengan COBIT 2019 |
| PA-EDM05 | 00 | 01 | §2 | M | Maksud proses disesuaikan dengan COBIT 2019 |
| PA-EDM05 | 00 | 01 | §4 | M | Peran RACI memakai peran COBIT 2019 yang dipetakan ke jabatan stasiun, ditambah tabel RACI per praktik |
| KE-EDM05-01 | 00 | 01 | §3 | M | Tanda aktivitas dinomori ulang sesuai COBIT 2019; butir 2 mencakup identifikasi dan pengelompokan stakeholder (EDM05.01.1), dengan sebutan Unit ATS yang diseragamkan |
| KE-EDM05-01 | 00 | 01 | §3 | M | Butir 3: disposisi peninjauan paling lambat 14 hari kerja sejak instruksi baru BMNas Pusat, perubahan peraturan, atau revisi LOCA (R2). Butir 5: data susulan dilaporkan terpisah (R6). Butir 6: persetujuan oleh Plh saat Kepala Stasiun berhalangan (R5). Butir 10: seluruh gangguan, termasuk gangguan ringan, dicatat di FM-EDM05-04 (R8) |
| KE-EDM05-02 | 00 | 01 | §3 | M | Tanda aktivitas dinomori ulang sesuai COBIT 2019. Butir 2: konfirmasi di *logbook* dinas jaga memuat nama penerima dan jam konfirmasi, dan tanda terima diarsipkan bersama FM-EDM05-03 (R4). Butir 6: revisi LOCA menjadi pemicu pemutakhiran FM-EDM05-02 dan daftar kontak di meja dinas jaga (R3) |
| KE-EDM05-03 | 00 | 01 | §3 | M | Butir 1: audit internal dijadwalkan tetap bulan Juni dan Desember dalam program audit internal tahunan (R10) |
| PS-EDM05-01 | 00 | 01 | §2 | M | Standar acuan menjadi COBIT 2019 EDM05.01 aktivitas 1, 2, dan 3; sebutan pihak dalam LOCA diseragamkan menjadi Unit ATS |
| PS-EDM05-01 | 00 | 01 | §3 | T | Indikator disposisi peninjauan paling lambat 14 hari kerja sejak pemicu (R2) |
| PS-EDM05-01 | 00 | 01 | §4 | M | Sebutan pihak dalam LOCA diseragamkan menjadi Unit ATS |
| PS-EDM05-01 | 00 | 01 | §6 | T | Aktivitas 3: identifikasi dan pengelompokan stakeholder (EDM05.01.1); aktivitas berikutnya dinomori ulang menjadi 4–9 dan diagram alir digambar ulang |
| PS-EDM05-01 | 00 | 01 | §6 | M | Aktivitas 1: pemicu peninjauan dan batas 14 hari kerja (R2) |
| PS-EDM05-02 | 00 | 01 | §2 | M | Standar acuan menjadi COBIT 2019 EDM05.01 aktivitas 4 dan EDM05.02 aktivitas 1; sebutan pihak dalam LOCA diseragamkan menjadi Unit ATS |
| PS-EDM05-02 | 00 | 01 | §3 | T | Indikator pemutakhiran FM-EDM05-02 dan daftar kontak paling lambat 14 hari kerja sejak LOCA revisi ditandatangani (R3) |
| PS-EDM05-02 | 00 | 01 | §6 | M | Aktivitas 1: revisi LOCA menjadi pemicu pemutakhiran (R3). Aktivitas 4: bukti penerimaan memuat nama penerima dan jam konfirmasi (R4) |
| PS-EDM05-02 | 00 | 01 | §6 | T | Aktivitas 10: pemutakhiran daftar kontak di meja dinas jaga (R3); diagram alir digambar ulang |
| PS-EDM05-03 | 00 | 01 | §2 | M | Standar acuan menjadi COBIT 2019 EDM05.02 aktivitas 2 dan 3 |
| PS-EDM05-03 | 00 | 01 | §3 | M | Indikator persetujuan mencakup Plh; ditambah indikator kertas kerja hitung ulang (R5, R6) |
| PS-EDM05-03 | 00 | 01 | §6 | M | Aktivitas 4: validasi dengan hitung ulang, kertas kerja terlampir, dan pemisahan data susulan (R6). Aktivitas 6: persetujuan oleh Plh saat Kepala Stasiun berhalangan (R5); diagram alir digambar ulang |
| PS-EDM05-04 | 00 | 01 | §2 | M | Standar acuan menjadi COBIT 2019 EDM05.02 aktivitas 4; sebutan pihak dalam LOCA diseragamkan menjadi Unit ATS |
| PS-EDM05-04 | 00 | 01 | §3 | M | Indikator pencatatan mencakup gangguan ringan; ditambah indikator latihan eskalasi dan pembekalan Observer baru (R7, R8) |
| PS-EDM05-04 | 00 | 01 | §6 | T | Aktivitas kesiapan K1–K3: pembekalan Observer baru, latihan eskalasi triwulanan, dan kartu tindakan cepat (R7) |
| PS-EDM05-04 | 00 | 01 | §6 | M | Aktivitas 2 memakai kartu tindakan cepat. Aktivitas 7: semua gangguan dicatat di FM-EDM05-04. Aktivitas 10 baru: pencocokan bulanan *logbook* dengan FM-EDM05-04; aktivitas arsip menjadi aktivitas 11 (R8); diagram alir digambar ulang |
| PS-EDM05-05 | 00 | 01 | §2 | M | Standar acuan menjadi COBIT 2019 EDM05.03 aktivitas 1 dan 2 |
| PS-EDM05-05 | 00 | 01 | §3 | M | Indikator: audit internal pada bulan Juni dan Desember (R10) |
| PS-EDM05-05 | 00 | 01 | §6 | M | Aktivitas 1: jadwal tetap Juni dan Desember (R10); diagram alir digambar ulang |
| PS-EDM05-06 | 00 | 01 | §2 | M | Standar acuan menjadi COBIT 2019 EDM05.03 aktivitas 3 |
| FM-EDM05-02 | 00 | 01 | – | T | Isian tanggal pemutakhiran terakhir, acuan nomor dan tanggal LOCA yang berlaku, dan kolom Kontak Dimutakhirkan (R3) |
| FM-EDM05-02 | 00 | 01 | – | M | Bukti penerimaan memuat nama penerima dan jam konfirmasi; tanda terima diarsipkan bersama FM-EDM05-03 (R4) |
| FM-EDM05-03 | 00 | 01 | – | T | Bagian B: daftar lampiran kertas kerja hitung ulang dan pemisahan data susulan (R6). Bagian C: pilihan persetujuan oleh Plh (R5) |
