# Penentuan Ruang Lingkup Audit

> Organisasi dalam studi kasus ini **fiktif** dan sama dengan Tugas 2. Hal-hal yang ditandai "asumsi" tidak menggambarkan kondisi stasiun tertentu.

## Kebutuhan Stakeholder

| Pendorong (*stakeholder drivers*) | Kebutuhan stakeholder (*stakeholder needs*) |
|---|---|
| Kewajiban laporan bulanan kepada BMNas Pusat (Laporan Teknisi, ketepatan waktu dan ketersediaan data pengamatan) | Informasi kondisi peralatan dan kinerja layanan TI yang akurat dan tepat waktu |
| LOCA dengan AirNav Indonesia dan pengelola bandara | Informasi gangguan peralatan dan diseminasi data yang cepat, sesuai jalur yang disepakati |
| Sistem manajemen mutu ISO 9001:2015 | Komunikasi dan pelaporan yang terdokumentasi, dapat ditelusuri, dan dinilai secara berkala |
| UU Keterbukaan Informasi Publik dan SPBE | Pelaporan yang transparan kepada pimpinan, regulator, dan masyarakat |

## Penurunan Tujuan (*Goals Cascade*)

Tujuan perusahaan (*enterprise goals*, EG) dipilih dari 13 EG COBIT 2019. Tujuan penyelarasan (*alignment goals*, AG) dan proses diturunkan dengan tabel pemetaan COBIT 2019 (P = primer, S = sekunder).

| Enterprise Goal | Dimensi BSC | Kaitan dengan stasiun | Alignment Goal | Hubungan EG → AG | Hubungan AG → EDM05 |
|---|---|---|---|---|---|
| EG07 Kualitas informasi manajemen | Pelanggan | Kepala Stasiun dan BMNas Pusat memutuskan perbaikan peralatan berdasarkan Laporan Teknisi dan data MetSoft V2 | AG10 Kualitas informasi manajemen I&T | P | P |
| EG03 Kepatuhan terhadap hukum dan peraturan eksternal | Keuangan | Laporan wajib kepada BMNas Pusat, kewajiban LOCA, ICAO Annex 3, UU KIP | AG11 Kepatuhan I&T terhadap kebijakan internal | P | S |
| EG11 Kepatuhan terhadap kebijakan internal | Internal | Kebijakan dan prosedur EDM05 (Tugas 2) serta prosedur ISO 9001:2015 | AG11 Kepatuhan I&T terhadap kebijakan internal | P | S |

EG04 (Kualitas informasi keuangan) juga terhubung secara primer ke AG10. EG04 tidak dipilih karena laporan keuangan stasiun berada di luar lingkup audit TI ini.

## Pemilihan Proses

Proses yang berhubungan primer dengan AG10 adalah EDM05, APO11, APO14, dan MEA01.

| Proses | Nama | Hubungan dengan AG10 | Keputusan |
|---|---|---|---|
| EDM05 | *Ensured Stakeholder Engagement* | P | **Diaudit** |
| APO11 | *Managed Quality* | P | Tidak diaudit; sudah dinilai melalui audit internal ISO 9001:2015 |
| APO14 | *Managed Data* | P | Tidak diaudit; dapat menjadi audit lanjutan |
| MEA01 | *Managed Performance and Conformance Monitoring* | P | Tidak diaudit; dapat menjadi audit lanjutan |

EDM05 dipilih karena:

1. EDM05 adalah satu-satunya proses tata kelola (domain EDM) yang berhubungan primer dengan AG10.
2. EDM05 juga mendukung AG11, sehingga mencakup tujuan kepatuhan EG03 dan EG11.
3. Kebijakan, prosedur, dan formulir EDM05 sudah dirancang pada Tugas 2, sehingga audit ini dapat menilai apakah rancangan tersebut dijalankan.

## Proses EDM05 dalam COBIT 2019

| Item | Keterangan |
|---|---|
| Domain | *Evaluate, Direct and Monitor* (EDM) |
| Proses | EDM05 *Ensured Stakeholder Engagement* (Memastikan Keterlibatan Stakeholder) |
| Deskripsi | Memastikan stakeholder dikenali dan dilibatkan dalam sistem tata kelola I&T, serta pengukuran dan pelaporan kinerja dan kepatuhan I&T dilakukan secara transparan, dengan stakeholder menyetujui tujuan, ukuran, dan tindakan perbaikan yang diperlukan |
| Tujuan (*purpose*) | Memastikan stakeholder mendukung strategi dan peta jalan I&T, komunikasi kepada stakeholder efektif dan tepat waktu, serta dasar pelaporan tersedia untuk meningkatkan kinerja |

| Praktik | Nama | Jumlah aktivitas | Tingkat kapabilitas aktivitas |
|---|---|---|---|
| EDM05.01 | Mengevaluasi kebutuhan keterlibatan dan pelaporan stakeholder | 4 | Level 2 (3 aktivitas), Level 3 (1 aktivitas) |
| EDM05.02 | Mengarahkan keterlibatan, komunikasi, dan pelaporan stakeholder | 4 | Level 2 (3 aktivitas), Level 3 (1 aktivitas) |
| EDM05.03 | Memantau keterlibatan stakeholder | 3 | Level 4 (3 aktivitas) |
| **Jumlah** | | **11** | Level 2: 6, Level 3: 2, Level 4: 3 |

## RACI EDM05

RACI COBIT 2019 untuk EDM05 menetapkan *Board* sebagai *Accountable* (A). *Executive Committee*, *Chief Executive Officer*, *Chief Risk Officer*, dan *Chief Information Officer* ditetapkan sebagai *Responsible* (R) pada ketiga praktik. Peran tersebut dipetakan ke jabatan stasiun sebagai berikut.

| Peran COBIT 2019 | Jabatan di stasiun | Alasan |
|---|---|---|
| *Board* dan *Chief Executive Officer* | Kepala Stasiun (KS) | Pimpinan tertinggi UPT dan pengambil keputusan akhir |
| *Executive Committee* | Kepala Subbagian Tata Usaha (KSTU) dan para Ketua Tim | Anggota rapat pimpinan dan tinjauan manajemen |
| *Chief Risk Officer* | Manajer Mutu (MM) | Mengelola risiko dan peluang dalam sistem manajemen mutu ISO 9001:2015 |
| *Chief Information Officer* | Ketua Tim Teknisi (KTT) | Penanggung jawab peralatan dan sistem TI stasiun |

Peran C dan I untuk jabatan lain ditetapkan oleh tim auditor sesuai tugas masing-masing.

| Praktik | KS | KSTU | MM | AI | KTO | KTUA | KTF | KTT | OBS | TEK |
|---|---|---|---|---|---|---|---|---|---|---|
| EDM05.01 | A | R | R | C | R | C | C | R | I | C |
| EDM05.02 | A | R | R | I | R | C | C | R | I | R |
| EDM05.03 | A | R | R | R | C | C | C | R | I | I |

Keterangan: KS = Kepala Stasiun; KSTU = Kepala Subbagian Tata Usaha; MM = Manajer Mutu; AI = Tim Auditor Internal; KTO = Ketua Tim Observasi; KTUA = Ketua Tim Udara Atas; KTF = Ketua Tim Forecaster; KTT = Ketua Tim Teknisi; OBS = Observer; TEK = Teknisi.

---

*Sumber: ISACA, COBIT 2019 Framework: Governance and Management Objectives, EDM05 (hlm. 49–51) dan Appendix A (hlm. 297–298); ISACA, COBIT 2019 Framework: Introduction and Methodology, Figure 4.17 dan 4.18 (hlm. 29–32).*
