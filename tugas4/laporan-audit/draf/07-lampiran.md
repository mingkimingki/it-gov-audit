# Lampiran

## Lampiran A – Kertas Kerja Hitung Ulang Ketersediaan Data AWOS

Sumber data adalah ekspor catatan waktu data terkirim di MetSoft V2. Sesuai FM-EDM05-03 Bagian B, ketersediaan data AWOS dihitung per menit: jumlah data menit yang terkirim tepat waktu dibanding jumlah menit dalam satu bulan (1.440 data per hari). Data yang dikirim susulan setelah gangguan pulih tidak dihitung sebagai data terkirim tepat waktu.

| Bulan | Jumlah hari | Data seharusnya (menit) | Terkirim tepat waktu | Hasil hitung ulang | Angka di Laporan Teknisi | Selisih (poin) | Hasil |
|---|---|---|---|---|---|---|---|
| Februari 2026 | 28 | 40.320 | 39.675 | 98,4% | 98,4% | 0,0 | Cocok |
| Mei 2026 | 31 | 44.640 | 43.881 | 98,3% | 98,3% | 0,0 | Cocok |
| Juli 2026 | 31 | 44.640 | 42.944 | 96,2% | 97,8% | 1,6 | **Tidak cocok** |
| November 2026 | 30 | 43.200 | 42.552 | 98,5% | 98,5% | 0,0 | Cocok |

Penjelasan selisih bulan Juli 2026: angka 97,8% di Laporan Teknisi berasal dari (42.944 + 720) ÷ 44.640. Angka 720 adalah data menit selama gangguan berat tanggal 17 Juli 2026, saat server lokal olah data mati selama ±12 jam. Data tersebut tersimpan di AWOS dan baru dikirim susulan setelah server pulih, tetapi dihitung sebagai data terkirim tepat waktu.

## Lampiran B – Pengujian Laporan Teknisi Tahun 2026

Batas pengiriman adalah tanggal 5 bulan berikutnya, melalui aplikasi pelaporan resmi BMNas.

| Bulan laporan | Validasi KTT | Persetujuan KS | Tanggal kirim | Bukti terima | Hasil |
|---|---|---|---|---|---|
| Januari | 2 Februari | 3 Februari | 4 Februari | Ada | Sesuai |
| Februari | 2 Maret | 3 Maret | 4 Maret | Ada | Sesuai |
| Maret | 2 April | 7 April | 3 April | Ada | **Disetujui setelah dikirim** |
| April | 4 Mei | 4 Mei | 5 Mei | Ada | Sesuai |
| Mei | 2 Juni | 3 Juni | 4 Juni | Ada | Sesuai |
| Juni | 2 Juli | 3 Juli | 3 Juli | Ada | Sesuai |
| Juli | 3 Agustus | 4 Agustus | 5 Agustus | Ada | Sesuai prosedur; **angka tidak akurat** (Lampiran A) |
| Agustus | Tidak ada | 6 September | 7 September | Ada | **Tanpa validasi; terlambat 2 hari** |
| September | 1 Oktober | 2 Oktober | 5 Oktober | Ada | Sesuai |
| Oktober | 2 November | 3 November | 4 November | Ada | Sesuai |
| November | 1 Desember | 2 Desember | 3 Desember | Ada | Sesuai |
| Desember | 4 Januari 2027 | 4 Januari 2027 | 5 Januari 2027 | Ada | Sesuai |

Rekapitulasi: validasi dan persetujuan lengkap sebelum dikirim 10 dari 12 laporan (83,3%); tepat waktu 11 dari 12 laporan (91,7%).

## Lampiran C – Pengujian Eskalasi Gangguan Tahun 2026

Waktu lapor adalah selisih antara waktu deteksi di *logbook* dinas jaga dan waktu laporan pertama kepada pihak sesuai tingkat gangguan.

| No. | Tanggal | Gangguan | Tingkat | Waktu lapor (menit) | Batas (menit) | Tepat waktu | Jalur cadangan | FM-EDM05-04 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12 Januari | Sensor kelembapan AWOS error | Ringan | 35 | 60 | Ya | — | Ada |
| 2 | 30 Januari | *Display* AWOS di Tower bermasalah | Ringan | 20 | 60 | Ya | — | Ada |
| 3 | 9 Februari | Integrasi AWOS–MetSoft V2 macet | Sedang | 12 | 15 | Ya | Ya | Ada |
| 4 | 23 Maret | Jaringan radar terputus | Sedang | 28 | 15 | **Tidak** | **Tidak** | Ada |
| 5 | 4 April | Webserver tidak dapat diakses publik | Ringan | 40 | 60 | Ya | — | Ada |
| 6 | 19 April | VPN internal kantor terganggu | Ringan | 25 | 60 | Ya | — | **Tidak ada** |
| 7 | 8 Juni | Sensor angin AWOS error | Ringan | 30 | 60 | Ya | — | Ada |
| 8 | 17 Juli | Server lokal olah data mati; MetSoft V2 tidak dapat digunakan | Berat | 4 | 5 | Ya | Ya | Ada |
| 9 | 21 Agustus | *Display* AWOS di Tower bermasalah | Ringan | 50 | 60 | Ya | — | **Tidak ada** |
| 10 | 2 September | Data METAR terlambat terkirim di MetSoft V2 | Sedang | 41 | 15 | **Tidak** | Ya | Ada |
| 11 | 25 September | Webserver tidak dapat diakses publik | Ringan | 45 | 60 | Ya | — | **Tidak ada** |
| 12 | 14 Oktober | Pengamatan udara atas gagal karena gangguan peralatan | Sedang | 10 | 15 | Ya | Ya | Ada |
| 13 | 20 November | Sensor tekanan AWOS error | Ringan | 25 | 60 | Ya | — | Ada |
| 14 | 6 Desember | Integrasi AWOS–MetSoft V2 macet | Sedang | 9 | 15 | Ya | Ya | Ada |

Rekapitulasi:

- Gangguan sedang dan berat yang dieskalasi tepat waktu: 4 dari 6 (66,7%).
- Jalur cadangan digunakan pada 5 dari 6 gangguan sedang dan berat.
- Gangguan yang tercatat di FM-EDM05-04: 11 dari 14 (78,6%).
- Seluruh gangguan ringan dilaporkan dalam batas 60 menit.

## Lampiran D – Pengujian Format, Saluran, dan Bukti Penerimaan Komunikasi

| No. | Komunikasi | Penerima | Saluran yang digunakan | Saluran menurut ketentuan | Bukti penerimaan | Hasil |
|---|---|---|---|---|---|---|
| 1 | Laporan Teknisi Mei 2026 | BMNas Pusat | Aplikasi pelaporan resmi | Aplikasi pelaporan resmi (KE-EDM05-02) | Konfirmasi aplikasi, 4 Juni 2026 | Sesuai |
| 2 | Laporan gangguan berat 17 Juli 2026 | BMNas Pusat | Surat dinas | Aplikasi pelaporan resmi (instruksi BMNas Pusat April 2026) | Tanda terima tidak diarsipkan | **Tidak sesuai** |
| 3 | Pemberitahuan gangguan 2 September 2026 | Unit ATS | Telepon ke nomor lama, lalu ke supervisor ATS melalui telepon Tower | Kontak koordinasi menurut LOCA revisi Juni 2026 | *Logbook* tidak mencatat nama penerima dan jam konfirmasi | **Tidak sesuai** |

## Lampiran E – Ringkasan Berita Acara Rapat Penutupan

| Item | Keterangan |
|---|---|
| Hari dan tanggal | Rabu, 27 Januari 2027 |
| Tempat | Ruang rapat Stasiun Meteorologi Kelas II Bandara Nusantara Jaya |
| Pihak yang diaudit | Kepala Stasiun, Kepala Subbagian Tata Usaha, Manajer Mutu, Ketua Tim Teknisi, Ketua Tim Observasi |
| Tim auditor | Ketua Tim, Pengawas/Reviewer, Auditor 1, Auditor 2, Auditor 3 |
| Pokok bahasan | Penyampaian hasil penilaian tingkat kapabilitas, enam temuan, dan dua belas rekomendasi |
| Hasil | Pihak yang diaudit menyetujui seluruh temuan dan rencana tindak lanjut (Bab 5) tanpa keberatan. Audit tindak lanjut disepakati pada Juli 2027 |

## Lampiran F – Daftar Singkatan

| Singkatan | Kepanjangan |
|---|---|
| AWOS | *Automated Weather Observing System* |
| BMNas | Badan Meteorologi Nasional |
| KS | Kepala Stasiun |
| KSTU | Kepala Subbagian Tata Usaha |
| KTO | Ketua Tim Observasi |
| KTT | Ketua Tim Teknisi |
| LOCA | *Letter of Operational Coordination Agreement* |
| MM | Manajer Mutu |
| Plh | Pelaksana harian |
| KE / PS / FM | Kebijakan / Prosedur / Formulir dalam dokumen tata kelola EDM05 |
| N / P / L / F | *Not / Partially / Largely / Fully achieved* |
