# Profil Studi Kasus

> Organisasi dalam studi kasus ini **fiktif**. Hal-hal yang ditandai "asumsi" tidak menggambarkan kondisi stasiun tertentu.

## Identitas Organisasi

| Item | Keterangan |
|---|---|
| Nama | Stasiun Meteorologi Kelas II Bandara Nusantara Jaya |
| Jenis organisasi | Instansi pemerintah, Unit Pelaksana Teknis (UPT) Badan Meteorologi, Klimatologi, dan Geofisika (BMKG) |
| Lokasi | Bandara Nusantara Jaya (fiktif) |
| Layanan utama | Informasi meteorologi untuk keselamatan penerbangan |
| Sistem manajemen mutu | ISO 9001:2015 |

## Produk dan Layanan

- Pengamatan cuaca permukaan rutin dan khusus (METAR/SPECI)
- Pengamatan udara atas
- Prakiraan cuaca bandara (TAF)
- Diseminasi informasi meteorologi kepada Unit ATS, pengelola bandara, maskapai, dan masyarakat

## Sistem TI

| Sistem | Fungsi |
|---|---|
| AWOS (*Automated Weather Observing System*) | Pengamatan cuaca permukaan otomatis |
| Server lokal olah data | Otomatisasi, pengolahan, dan pengiriman data pengamatan |
| Sistem integrasi AWOS–BMKGSoft V2 | Pengiriman data AWOS secara otomatis ke BMKGSoft V2; berjalan di server lokal olah data |
| BMKGSoft V2 | Pengiriman seluruh data pengamatan dan pemantauan pengiriman data, termasuk catatan waktu data observasi terkirim |
| Peralatan pengamatan udara atas | Pengamatan kondisi atmosfer lapisan atas |
| Radar cuaca | Pemantauan kondisi cuaca di sekitar bandara |
| *Display* AWOS di Tower (asumsi) | Penyajian data AWOS kepada Unit ATS |
| Webserver | Diseminasi informasi METAR, TAF, SPECI, dan informasi publik melalui website stasiun, sekaligus jalur cadangan diseminasi |
| Media sosial resmi | Penyampaian informasi kepada pengguna dan masyarakat |
| Jaringan lokal (LAN) | Jaringan internal kantor yang menghubungkan seluruh perangkat |
| Jaringan VPN | Jaringan internal kantor dan jaringan radar |
| Komputer kerja | Pendukung pekerjaan operasional dan administrasi |

### Alur Data

![Alur data sistem TI stasiun](gambar/alur-data.png)

## Struktur Organisasi

| Singkatan | Jabatan |
|---|---|
| KS | Kepala Stasiun |
| KSTU | Kepala Subbagian Tata Usaha |
| MM | Manajer Mutu (ISO 9001:2015) |
| AI | Tim Auditor Internal |
| KTO | Ketua Tim Observasi |
| KTUA | Ketua Tim Udara Atas |
| KTF | Ketua Tim Forecaster |
| KTT | Ketua Tim Teknisi |
| OBS | Observer (dinas jaga) |
| TEK | Teknisi |

## Stakeholder

| Internal | Eksternal |
|---|---|
| Kepala Stasiun | BMKG Pusat / Balai Besar MKG Wilayah |
| Subbagian Tata Usaha | AirNav Indonesia – Unit ATS (Tower/APP) |
| Manajer Mutu dan Tim Auditor Internal | Pengelola bandara |
| Tim Observasi | Maskapai penerbangan (FOO/pilot) |
| Tim Udara Atas | Direktorat Jenderal Perhubungan Udara (regulator) |
| Tim Forecaster | Masyarakat umum |
| Tim Teknisi | |

## Aturan dan Kesepakatan Terkait

- Undang-Undang No. 31 Tahun 2009 tentang Meteorologi, Klimatologi, dan Geofisika
- Undang-Undang No. 14 Tahun 2008 tentang Keterbukaan Informasi Publik
- Peraturan Presiden No. 95 Tahun 2018 tentang Sistem Pemerintahan Berbasis Elektronik (SPBE)
- ICAO Annex 3 – *Meteorological Service for International Air Navigation*
- Peraturan Kementerian Perhubungan tentang layanan meteorologi penerbangan (CASR Part 174) — *nomor peraturan perlu dicek*
- ISO 9001:2015 – Sistem Manajemen Mutu
- LOCA (*Letter of Operational Coordination Agreement*) dengan AirNav Indonesia dan pengelola bandara

## Laporan Wajib Terkait TI

| Laporan | Isi | Frekuensi | Penerima |
|---|---|---|---|
| Informasi ketepatan waktu dan ketersediaan data pengamatan | Persentase data pengamatan (METAR/SPECI, udara atas) terkirim tepat waktu berdasarkan catatan BMKGSoft V2 | Bulanan | BMKG Pusat dan Unit ATS |
| Laporan Teknisi | Kondisi peralatan, ketersediaan alat (*uptime*), dan ketersediaan data (persentase data pengamatan terkirim dibanding yang seharusnya) | Bulanan | BMKG Pusat / Balai Besar MKG Wilayah (asumsi) |
| Laporan gangguan | Gangguan peralatan dan diseminasi data beserta penanganannya | Setiap kejadian | Sesuai tingkat gangguan dan LOCA |
| Laporan kinerja instansi (LAKIP/SAKIP) | Capaian kinerja, termasuk kinerja layanan berbasis TI | Tahunan | BMKG Pusat |
| Laporan audit internal dan tinjauan manajemen | Hasil penilaian sistem manajemen mutu | Sesuai program ISO 9001:2015 | Kepala Stasiun |

## Jalur Cadangan Diseminasi

Jika BMKGSoft V2 tidak dapat digunakan, informasi disampaikan melalui website, media sosial resmi, dan media lain yang disepakati dalam LOCA.
