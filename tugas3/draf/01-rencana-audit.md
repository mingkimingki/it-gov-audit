# Dokumen Rencana Audit

> Isi berkas ini dimasukkan ke "Template Audit Plan TI.docx" oleh `tools/build_docx.py`. Judul tingkat 2 (`##`) harus sama dengan judul bagian di templat. Bagian bertanda "(tambahan)" tidak ada di templat; bagian ini ditambahkan sesuai materi Audit Planning (kriteria, teknik penilaian, risiko audit, dan rencana komunikasi).

## Judul Audit

Audit Tata Kelola TI Proses EDM05 *Ensured Stakeholder Engagement* (COBIT 2019) pada Stasiun Meteorologi Kelas II Bandara Nusantara Jaya

## Sampul

Daftar anggota kelompok yang ditulis di sampul, menggantikan baris "KELOMPOK …." pada templat.

- DAFTAR ANGGOTA KELOMPOK
- YOHANNES (25.55.2910)
- EKA PUTRA KURNIA (25.55.2927)
- ERLISNAWATI (25.55.2882)
- SRI REJEKI (25.55.2906)

## Identitas Perusahaan

Organisasi yang diaudit **fiktif** dan sama dengan studi kasus Tugas 2. Hal-hal yang ditandai "asumsi" tidak menggambarkan kondisi stasiun tertentu.

### Identifikasi 5W1H

| Unsur | Keterangan |
|---|---|
| *What* (apa) | Stasiun Meteorologi Kelas II Bandara Nusantara Jaya, Unit Pelaksana Teknis (UPT) Badan Meteorologi Nasional (BMNas) yang menyediakan informasi meteorologi penerbangan: pengamatan cuaca permukaan (METAR/SPECI), pengamatan udara atas, dan prakiraan cuaca bandara (TAF) |
| *Who* (siapa) | Kepala Stasiun, Subbagian Tata Usaha, Tim Observasi, Tim Udara Atas, Tim Forecaster, dan Tim Teknisi. Pengguna layanan: Unit ATS AirNav Indonesia, pengelola bandara, maskapai, dan masyarakat |
| *Where* (di mana) | Bandara Nusantara Jaya (fiktif) |
| *When* (kapan) | Pengamatan dan diseminasi berjalan setiap hari selama jam operasi bandara (asumsi: 24 jam); laporan wajib disampaikan bulanan, tahunan, dan setiap terjadi gangguan |
| *Why* (mengapa) | Mendukung keselamatan penerbangan sesuai UU No. 31 Tahun 2009 tentang Meteorologi, Klimatologi, dan Geofisika serta ICAO Annex 3 |
| *How* (bagaimana) | Data diperoleh dari AWOS, peralatan udara atas, dan radar cuaca; diolah di server lokal olah data; dikirim melalui MetSoft V2; disebarkan juga melalui website dan media sosial resmi sebagai jalur cadangan |

### Visi dan Misi (asumsi)

**Visi:** Menjadi penyedia informasi meteorologi penerbangan yang cepat, tepat, akurat, dan terpercaya di Bandara Nusantara Jaya.

**Misi:**

1. Menyelenggarakan pengamatan cuaca permukaan dan udara atas secara berkesinambungan.
2. Menyediakan prakiraan dan informasi meteorologi penerbangan sesuai standar ICAO.
3. Menyebarluaskan informasi meteorologi secara tepat waktu kepada Unit ATS, pengelola bandara, maskapai, dan masyarakat.
4. Menerapkan sistem manajemen mutu ISO 9001:2015 dan tata kelola TI yang transparan.

### Target Sasaran (*Balanced Scorecard*, asumsi)

| Perspektif | Sasaran (*Objective*) | Ukuran (*Measure*) | Target | Inisiatif (*Initiative*) |
|---|---|---|---|---|
| Pelanggan | Informasi meteorologi diterima pengguna tepat waktu | Persentase METAR/SPECI terkirim tepat waktu menurut catatan MetSoft V2 | ≥ 98% per bulan | Integrasi otomatis AWOS–MetSoft V2 dan jalur cadangan diseminasi |
| Pelanggan | Pengguna layanan puas | Persentase responden puas pada survei kepuasan tahunan | ≥ 80% | Survei kepuasan stakeholder (PS-EDM05-06) |
| Proses internal | Peralatan pengamatan selalu siap | Ketersediaan alat (*uptime*) AWOS | ≥ 95% per bulan | Pemeliharaan preventif terjadwal |
| Proses internal | Laporan wajib lengkap, akurat, dan tepat waktu | Persentase Laporan Teknisi disampaikan tepat waktu tanpa koreksi | 100% | Validasi dan persetujuan laporan berjenjang (PS-EDM05-03) |
| Pembelajaran dan pertumbuhan | Pegawai kompeten | Persentase observer dan teknisi yang mengikuti pelatihan dalam setahun | ≥ 80% | Pelatihan teknis BMNas dan *in-house training* |
| Keuangan | Anggaran pemeliharaan peralatan digunakan sesuai rencana | Realisasi anggaran pemeliharaan peralatan | ≥ 95% per tahun | Perencanaan anggaran berdasarkan kondisi peralatan |

### Sistem TI

| Sistem | Fungsi |
|---|---|
| AWOS (*Automated Weather Observing System*) | Pengamatan cuaca permukaan otomatis |
| Server lokal olah data | Pengolahan dan pengiriman otomatis data pengamatan |
| MetSoft V2 | Pengiriman data pengamatan dan pencatatan waktu data terkirim |
| Peralatan udara atas dan radar cuaca | Pengamatan atmosfer lapisan atas dan pemantauan cuaca di sekitar bandara |
| Webserver dan media sosial resmi | Diseminasi informasi publik dan jalur cadangan diseminasi |
| LAN dan VPN | Jaringan kantor dan jaringan radar |

## Struktur Organisasi

![Struktur organisasi Stasiun Meteorologi Kelas II Bandara Nusantara Jaya](../../tugas2/draf/gambar/struktur-organisasi.png)

| Jabatan | Tugas terkait pelaporan dan komunikasi TI |
|---|---|
| Kepala Stasiun (KS) | Menetapkan arah, menyetujui laporan wajib, dan berkomunikasi dengan BMNas Pusat serta mitra LOCA |
| Kepala Subbagian Tata Usaha (KSTU) | Mengelola administrasi surat, pengiriman, dan arsip laporan |
| Manajer Mutu (MM) dan Tim Auditor Internal (AI) | Mengelola sistem manajemen mutu ISO 9001:2015, audit internal, dan tinjauan manajemen |
| Ketua Tim Observasi (KTO) dan Observer (OBS) | Melaksanakan pengamatan, memantau pengiriman data, dan melaporkan gangguan saat dinas jaga |
| Ketua Tim Udara Atas (KTUA) | Mengelola pengamatan udara atas |
| Ketua Tim Forecaster (KTF) | Menyusun prakiraan cuaca bandara (TAF) |
| Ketua Tim Teknisi (KTT) dan Teknisi (TEK) | Memelihara peralatan dan sistem TI serta menyusun Laporan Teknisi bulanan |

## Dasar Pelaksanaan Audit

1. Surat permintaan audit tata kelola TI dari Kepala Stasiun Meteorologi Kelas II Bandara Nusantara Jaya (fiktif).
2. Undang-Undang No. 31 Tahun 2009 tentang Meteorologi, Klimatologi, dan Geofisika.
3. Undang-Undang No. 14 Tahun 2008 tentang Keterbukaan Informasi Publik.
4. Peraturan Presiden No. 95 Tahun 2018 tentang Sistem Pemerintahan Berbasis Elektronik, termasuk ketentuan audit Teknologi Informasi dan Komunikasi.
5. ICAO Annex 3 – *Meteorological Service for International Air Navigation*.
6. ISO 9001:2015 – Sistem Manajemen Mutu, klausul 9.2 (Audit Internal).
7. LOCA (*Letter of Operational Coordination Agreement*) antara stasiun, AirNav Indonesia, dan pengelola bandara.
8. Kebijakan, prosedur, dan formulir EDM05 stasiun (KE-EDM05, PS-EDM05, dan FM-EDM05, hasil Tugas 2).
9. ISACA, COBIT 2019 *Framework: Governance and Management Objectives*, proses EDM05.

## Tujuan Audit

1. Mengukur tingkat kapabilitas proses EDM05 saat ini berdasarkan aktivitas COBIT 2019 dan membandingkannya dengan target tingkat kapabilitas 3 (asumsi target stasiun).
2. Menguji kepatuhan (*compliance*) pelaksanaan pelaporan dan komunikasi TI terhadap kebijakan dan prosedur EDM05, LOCA, dan ketentuan BMNas Pusat.
3. Menilai kelengkapan, keakuratan, dan ketepatan waktu laporan wajib terkait TI, terutama Laporan Teknisi dan laporan ketersediaan data pengamatan.
4. Menilai apakah gangguan peralatan dan diseminasi data dieskalasi kepada pihak yang tepat dalam batas waktu yang ditetapkan.
5. Memberikan rekomendasi perbaikan atas kelemahan yang ditemukan.

## Ruang Lingkup Audit

<!-- Deskripsi ruang lingkup diambil dari 00-ruang-lingkup.md oleh build_docx.py -->

### Objek Audit

1. Evaluasi kebutuhan keterlibatan dan pelaporan stakeholder (EDM05.01): daftar stakeholder, daftar kebutuhan pelaporan, dan prinsip komunikasi.
2. Pengarahan keterlibatan, komunikasi, dan pelaporan stakeholder (EDM05.02): strategi komunikasi, validasi dan persetujuan laporan wajib, serta eskalasi gangguan.
3. Pemantauan keterlibatan stakeholder (EDM05.03): penilaian efektivitas pelaporan dan komunikasi serta survei kepuasan stakeholder.
4. Sumber data laporan wajib: catatan pengiriman data MetSoft V2, Laporan Teknisi bulanan, serta website dan media sosial resmi sebagai jalur cadangan. Bagian ini diperiksa hanya sebagai bukti pelaporan; keamanan dan operasi sistem tidak termasuk lingkup audit.

### Yang Diaudit

1. Kepala Stasiun
2. Kepala Subbagian Tata Usaha
3. Manajer Mutu dan Tim Auditor Internal
4. Ketua Tim Teknisi dan Teknisi
5. Ketua Tim Observasi dan Observer dinas jaga
6. Ketua Tim Udara Atas dan Ketua Tim Forecaster (sebagai narasumber)
7. Unit ATS AirNav Indonesia (konfirmasi penerimaan laporan gangguan, atas persetujuan Kepala Stasiun)

### Periode

1 Januari 2026 s.d. 31 Desember 2026

## Metode

1. **Kajian dokumen**: memeriksa kebijakan, prosedur, dan formulir EDM05, laporan wajib tahun 2026, notulen rapat pimpinan dan tinjauan manajemen, serta laporan audit internal.
2. **Wawancara**: menanyai pihak yang diaudit berdasarkan checklist audit dengan pola 5W1H.
3. **Observasi**: menyaksikan langsung penyusunan dan validasi laporan, catatan pengiriman data di MetSoft V2, serta peragaan langkah Observer saat AWOS gagal mengirim data.
4. **Pengujian sampel**: menghitung ulang ketersediaan data dari catatan MetSoft V2, lalu membandingkannya dengan angka di Laporan Teknisi. Ketepatan waktu pengiriman laporan dan eskalasi gangguan juga diperiksa.

## Kriteria dan Teknik Penilaian (tambahan)

**Kriteria audit:**

1. Aktivitas proses EDM05 dan tingkat kapabilitasnya menurut COBIT 2019.
2. Kebijakan, prosedur, dan formulir EDM05 stasiun.
3. ISO 9001:2015 klausul 7.4 (Komunikasi), 7.5 (Informasi terdokumentasi), 9.1.2 (Kepuasan pelanggan), dan 9.2 (Audit internal).
4. Ketentuan pelaporan dan koordinasi dalam LOCA.

**Teknik penilaian:** Setiap aktivitas dalam checklist diberi rating dengan skala COBIT 2019 berikut.

| Rating | Arti | Tingkat pencapaian |
|---|---|---|
| N (*Not*) | Tidak tercapai | < 15% |
| P (*Partially*) | Tercapai sebagian | 15%–50% |
| L (*Largely*) | Sebagian besar tercapai | > 50%–85% |
| F (*Fully*) | Tercapai penuh | > 85% |

Tim auditor menetapkan aturan berikut. Suatu tingkat kapabilitas dinyatakan tercapai jika semua aktivitas pada tingkat itu bernilai L atau F, dan semua aktivitas pada tingkat di bawahnya bernilai F. Lembar check list sistem informasi memakai skala Guttman (Ya/Tidak).

## Risiko Audit (tambahan)

| Jenis risiko | Uraian | Tanggapan tim auditor |
|---|---|---|
| Risiko bawaan (*inherent risk*) | Isi laporan wajib bergantung pada data otomatis dari AWOS dan MetSoft V2, dan laporan diterima banyak pihak eksternal, sehingga kesalahan data langsung memengaruhi keputusan stakeholder | Pengujian difokuskan pada laporan ketersediaan data dan eskalasi gangguan |
| Risiko kontrol (*control risk*) | Kebijakan dan prosedur EDM05 tergolong baru dan validasi laporan bergantung pada sedikit orang, sehingga kontrol mungkin belum dijalankan secara konsisten | Pelaksanaan kontrol diuji dari bukti tanda tangan validasi dan persetujuan (FM-EDM05-03) |
| Risiko deteksi (*detection risk*) | Auditor tidak menemukan kesalahan karena bukti hanya berupa keterangan lisan | Setiap jawaban wawancara dikonfirmasi dengan dokumen atau observasi; Reviewer menelaah seluruh kertas kerja |
| Risiko sampling (*sampling risk*) | Sampel yang diperiksa tidak mewakili keadaan sebenarnya | Seluruh 12 Laporan Teknisi dan seluruh kejadian gangguan tahun 2026 diperiksa; perhitungan ulang data MetSoft V2 dilakukan pada 4 bulan yang dipilih acak, satu bulan per triwulan |

## Susunan Anggota Tim Auditor

| No. | Nama | NIM | Peran Dalam Tim | Jabatan |
|---|---|---|---|---|
| 1. | EKA PUTRA KURNIA | 25.55.2927 | Penanggung Jawab | Mahasiswa S2 PJJ Informatika |
| 2. | YOHANNES | 25.55.2910 | Pengawas | Mahasiswa S2 PJJ Informatika |
| 3. | EKA PUTRA KURNIA | 25.55.2927 | Ketua Tim | Mahasiswa S2 PJJ Informatika |
| 4. | YOHANNES | 25.55.2910 | Reviewer | Mahasiswa S2 PJJ Informatika |
| 5. | ERLISNAWATI | 25.55.2882 | Auditor 1 | Mahasiswa S2 PJJ Informatika |
| 6. | SRI REJEKI | 25.55.2906 | Auditor 2 | Mahasiswa S2 PJJ Informatika |
| 7. | EKA PUTRA KURNIA | 25.55.2927 | Auditor 3 | Mahasiswa S2 PJJ Informatika |

## Jadwal Pelaksanaan

| No. | Kegiatan | Perencanaan |
|---|---|---|
| | **Persiapan:** | |
| 1 | Penyusunan dan persetujuan rencana audit | 7–9 Desember 2026 |
| 2 | Penyusunan checklist audit dan surat permintaan dokumen | 10–11 Desember 2026 |
| | **Pendahuluan:** | |
| 3 | Rapat pembukaan (*entry meeting*) dengan Kepala Stasiun dan pihak yang diaudit | 14 Desember 2026 |
| 4 | Kajian awal dokumen EDM05 dan laporan wajib tahun 2026 | 15–18 Desember 2026 |
| | **Pelaksanaan:** | |
| 5 | Wawancara dan observasi di stasiun | 4–8 Januari 2027 |
| 6 | Pengujian sampel laporan dan penilaian tingkat kapabilitas | 11–15 Januari 2027 |
| | **Pelaporan:** | |
| 7 | Penyusunan draf laporan dan konfirmasi temuan kepada pihak yang diaudit | 18–22 Januari 2027 |
| 8 | Rapat penutupan (*exit meeting*) dan penyerahan laporan akhir | 25–29 Januari 2027 |

## Rencana Komunikasi (tambahan)

| Kegiatan | Waktu | Dari → Kepada | Media |
|---|---|---|---|
| Pemberitahuan audit dan permintaan dokumen | 11 Desember 2026 | Ketua Tim → Kepala Stasiun | Surat dan surel |
| Rapat pembukaan | 14 Desember 2026 | Tim auditor → Kepala Stasiun dan pihak yang diaudit | Tatap muka atau daring |
| Laporan kemajuan | Setiap Jumat selama pelaksanaan | Ketua Tim → Pengawas dan Kepala Stasiun | Surel |
| Konfirmasi temuan | 18–22 Januari 2027 | Auditor → pihak yang diaudit terkait | Rapat singkat |
| Rapat penutupan dan penyerahan laporan | 25–29 Januari 2027 | Tim auditor → Kepala Stasiun | Tatap muka |

Hambatan selama audit, misalnya dokumen tidak tersedia atau narasumber berhalangan, dilaporkan Ketua Tim kepada Pengawas paling lambat satu hari kerja.

## Lain-Lain

Apabila diperlukan, Pengawas dan atau Penanggung Jawab Tim dapat menambah/ mengurangi anggota tim dan narasumber.

Seluruh dokumen dan keterangan yang diperoleh selama audit dijaga kerahasiaannya dan hanya digunakan untuk keperluan audit ini.

## Pengesahan

| Item | Isi |
|---|---|
| Tempat dan tanggal | Yogyakarta, 4 Desember 2026 |
| Jabatan | Penanggung Jawab Tim Audit |
| Nama | EKA PUTRA KURNIA |
| NIK/NIM | 25.55.2927 |
