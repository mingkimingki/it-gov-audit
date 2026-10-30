# Jawaban UTS Information Technology Audit

**Mata Kuliah:** Information Technology Audit (PJ0063)  
**Studi Kasus:** PT Digital Nusantara  
**Kerangka Kerja:** COBIT 2019

**Asumsi istilah.** Soal menyebut "domain APO01" dan "subdomain". Dalam istilah resmi COBIT 2019, APO01 adalah *objektif manajemen*, sedangkan APO01.01–APO01.11 adalah *praktik manajemen*. Jawaban ini memaknai "subdomain" sebagai praktik APO01.xx, dan "subdomain lainnya" sebagai objektif COBIT lain yang terkait (APO06, APO09, MEA01, EDM05).

## Soal 1.a. Identifikasi Permasalahan Tata Kelola TI dan Subdomain yang Sesuai

PT Digital Nusantara merupakan perusahaan distribusi berbasis digital yang menggunakan *Enterprise Resource Planning* (ERP) untuk mendukung operasional bisnis. Namun, perusahaan belum memiliki kebijakan tata kelola TI yang terdokumentasi, pembagian tanggung jawab divisi TI belum jelas, pengambilan keputusan masih informal, standar evaluasi layanan TI belum tersedia, serta pelaporan anggaran dan kinerja TI belum transparan. Kondisi tersebut menunjukkan bahwa tata kelola TI belum berjalan secara terstruktur.

APO01 (*Managed I&T Management Framework*) dalam COBIT 2019 bertujuan membentuk cara mengelola TI yang konsisten, mencakup proses, struktur organisasi, peran dan tanggung jawab, kebijakan dan prosedur, keterampilan, budaya, serta layanan dan aplikasi pendukung.

Identifikasi permasalahan dan subdomain yang relevan adalah sebagai berikut.

| No. | Permasalahan | Praktik APO01 yang relevan | Objektif pendukung | Penjelasan |
|---|---|---|---|---|
| 1 | Belum ada kebijakan tata kelola TI yang terdokumentasi. | APO01.01, APO01.09 | – | Perusahaan belum merancang sistem manajemen TI dan belum menetapkan serta mengomunikasikan kebijakan dan prosedur TI. |
| 2 | Pembagian tugas dan tanggung jawab divisi TI belum jelas. | APO01.04, APO01.05 | – | Struktur organisasi TI, peran, tanggung jawab, dan kewenangan setiap personel belum ditetapkan. |
| 3 | Pengambilan keputusan TI dilakukan secara informal. | APO01.04, APO01.02 | – | APO01.04 menuntut struktur yang memungkinkan pengambilan keputusan efektif, termasuk identifikasi keputusan yang diperlukan dan hak keputusan. APO01.02 menuntut keputusan dikomunikasikan secara resmi. |
| 4 | Belum tersedia standar evaluasi kinerja layanan TI. | APO01.03, APO01.11 | APO09, MEA01 | Proses manajemen TI belum dijalankan dengan ukuran yang jelas sehingga perbaikan berkelanjutan tidak dapat dilakukan. Standar layanan diatur APO09, sedangkan pemantauan kinerja diatur MEA01. |
| 5 | Pelaporan penggunaan anggaran dan performa layanan TI kurang transparan. | APO01.02, APO01.10 | APO06, MEA01, EDM05 | APO01 tidak memiliki praktik khusus pelaporan, sehingga diperlukan APO06 untuk anggaran dan biaya, MEA01 untuk pelaporan kinerja, dan EDM05 untuk memastikan pelaporan yang transparan kepada stakeholder. APO01.10 menyediakan alat pendukung seperti dasbor pelaporan. |

Selain lima permasalahan di atas, auditor perlu memverifikasi dua dugaan yang belum disebutkan secara eksplisit dalam kasus:

- **APO01.07 (*Define information (data) and system ownership*)**: apakah pemilik data dan sistem ERP sudah ditetapkan. Ketidakjelasan tanggung jawab divisi TI berpotensi juga terjadi pada kepemilikan ERP.
- **APO01.08 (*Define target skills and competencies*)**: apakah kompetensi yang dibutuhkan untuk menjalankan peran baru sudah ditetapkan.

Dengan demikian, fokus pemeriksaan adalah APO01.01, APO01.02, APO01.03, APO01.04, APO01.05, APO01.09, APO01.10, dan APO01.11, ditambah APO01.07 dan APO01.08 sebagai dugaan yang perlu diverifikasi. Objektif APO06, APO09, MEA01, dan EDM05 digunakan sebagai pendukung untuk aspek anggaran, tingkat layanan, pemantauan kinerja, dan transparansi kepada stakeholder.

## Soal 1.b. Tahapan Audit untuk Mengevaluasi Implementasi APO01

Tahapan audit TI pada PT Digital Nusantara dilakukan secara sistematis sebagai berikut.

**1. Perencanaan audit**

Auditor menetapkan tujuan, ruang lingkup, kriteria, tim, dan jadwal audit. Tujuan audit adalah mengevaluasi penerapan kerangka manajemen TI berdasarkan APO01 COBIT 2019. Ruang lingkup meliputi praktik APO01 yang dipilih pada Soal 1.a. Kriteria audit adalah aktivitas setiap praktik dalam *COBIT 2019 Framework: Governance and Management Objectives*. Pihak yang diwawancarai ditentukan berdasarkan matriks RACI APO01, misalnya direksi, kepala divisi TI, dan pemilik proses bisnis pengguna ERP.

**2. Pemahaman organisasi**

Auditor mempelajari profil perusahaan, strategi bisnis, struktur organisasi, proses bisnis distribusi, dan peran ERP dalam operasional. Tahap ini membantu auditor memahami konteks sebelum memeriksa bukti.

**3. Pengumpulan bukti audit**

Auditor menyusun daftar pertanyaan dan daftar periksa dari aktivitas setiap praktik APO01. Bukti dikumpulkan melalui wawancara, kuesioner, observasi, serta pemeriksaan dokumen dan sistem, misalnya dokumen kebijakan TI, struktur organisasi, uraian pekerjaan, notulen rapat, laporan anggaran, catatan insiden, dan laporan kinerja layanan ERP.

**4. Penilaian kapabilitas proses**

Auditor menilai setiap aktivitas dengan rating *Fully* (lebih dari 85%), *Largely* (50–85%), *Partially* (15–50%), atau *Not* (kurang dari 15%). Hasilnya digunakan untuk menentukan *capability level* saat ini pada skala 0 sampai 5. Level 0 berarti proses belum mencapai tujuannya, sedangkan level 5 berarti proses terus diperbaiki secara berkelanjutan. Penilaian harus berdasarkan bukti pelaksanaan, bukan semata-mata keberadaan dokumen.

**5. Penetapan level target dan analisis kesenjangan (*gap analysis*)**

Auditor bersama manajemen menetapkan *capability level* target sesuai kebutuhan bisnis, misalnya level 3 (proses terdefinisi dan terstandar). Selisih antara level saat ini dan level target merupakan kesenjangan. Contohnya, jika APO01.09 saat ini berada pada level 1 karena kebijakan belum terdokumentasi, sedangkan targetnya level 3, maka terdapat kesenjangan dua level.

**6. Analisis temuan**

Setiap kesenjangan disusun sebagai temuan dengan unsur kondisi, kriteria, penyebab, dan akibat. Temuan diprioritaskan berdasarkan risiko terhadap operasional ERP, keamanan informasi, efisiensi biaya, dan pencapaian tujuan bisnis.

**7. Pelaporan, rekomendasi, dan tindak lanjut**

Auditor menyampaikan laporan kepada manajemen yang memuat temuan, *capability level* saat ini dan target, kesenjangan, risiko, serta rekomendasi perbaikan. Setelah laporan disetujui, perusahaan menyusun rencana tindak lanjut, dan auditor memantau pelaksanaannya secara berkala.

Melalui tahapan tersebut, audit diharapkan menghasilkan gambaran objektif mengenai kondisi tata kelola TI serta langkah perbaikan yang sesuai dengan kebutuhan perusahaan.

## Soal 1.c. Rekomendasi Perbaikan Tata Kelola TI

Rekomendasi berikut disusun sejajar dengan lima permasalahan pada Soal 1.a. APO01 digunakan sebagai kerangka utama, sedangkan objektif lain digunakan sebagai pendukung.

**R1. Menyusun dan mengesahkan kebijakan serta kerangka tata kelola TI** (masalah 1; APO01.01, APO01.09)

Perusahaan perlu menyusun kerangka manajemen TI dan kebijakan tata kelola TI yang mencakup tujuan, ruang lingkup, prinsip, kewenangan, prosedur, serta mekanisme evaluasi. Kebijakan harus disahkan oleh direksi dan dikomunikasikan kepada seluruh personel terkait. Tujuannya adalah memastikan pengelolaan TI berjalan secara konsisten dan selaras dengan tujuan bisnis.

**R2. Memperjelas struktur organisasi, peran, dan tanggung jawab TI** (masalah 2; APO01.04, APO01.05, didukung APO01.07 dan APO01.08)

Perusahaan perlu menetapkan struktur organisasi TI, uraian pekerjaan, dan matriks RACI (*Responsible*, *Accountable*, *Consulted*, *Informed*). Pemilik data dan sistem ERP juga perlu ditetapkan, demikian pula kompetensi yang dibutuhkan setiap peran beserta rencana pelatihannya. Tujuannya adalah menghindari tumpang tindih pekerjaan, memperjelas pertanggungjawaban, dan memastikan setiap peran diisi personel yang kompeten.

**R3. Memformalkan proses pengambilan keputusan TI** (masalah 3; APO01.04, APO01.02)

Perusahaan perlu membentuk komite pengarah TI (*IT steering committee*) dengan anggota, kewenangan, dan jadwal rapat yang jelas. Keputusan mengenai pengembangan ERP, perubahan sistem, anggaran, dan prioritas pekerjaan harus diputuskan dalam forum tersebut, dicatat dalam notulen, dan dikomunikasikan kepada pihak terkait. Tujuannya adalah meningkatkan konsistensi, akuntabilitas, dan keselarasan keputusan TI dengan strategi bisnis.

**R4. Menetapkan standar evaluasi kinerja layanan TI dan perbaikan berkelanjutan** (masalah 4; APO01.03, APO01.11, APO09, MEA01)

Perusahaan perlu menetapkan katalog layanan TI dan *Service Level Agreement* (SLA) untuk layanan ERP, serta indikator kinerja utama atau *Key Performance Indicators* (KPI), seperti ketersediaan ERP dan waktu penyelesaian insiden. Hasil pengukuran dievaluasi secara berkala dan digunakan untuk memperbaiki proses manajemen TI. Tujuannya adalah menyediakan ukuran objektif untuk menilai kualitas layanan dan mendorong perbaikan yang berkelanjutan.

**R5. Meningkatkan transparansi pelaporan anggaran dan kinerja TI** (masalah 5; APO01.02, APO01.10, APO06, MEA01, EDM05)

Perusahaan perlu menyusun laporan berkala yang membandingkan anggaran dengan realisasi biaya, menjelaskan penyimpangan, dan menyajikan pencapaian KPI layanan. Laporan disampaikan kepada direksi dan stakeholder melalui format baku dan dasbor. Tujuannya adalah meningkatkan akuntabilitas penggunaan anggaran dan memberikan informasi yang dapat diverifikasi untuk pengambilan keputusan.

Secara keseluruhan, rekomendasi tersebut diharapkan membentuk tata kelola TI yang terdokumentasi, memiliki pembagian tanggung jawab yang jelas, transparan dalam pengambilan keputusan dan pelaporan, serta dapat diukur dan ditingkatkan secara berkelanjutan.

## Soal 2.a. Langkah-Langkah Perbaikan dan Tujuan Setiap Rekomendasi

Pendampingan perbaikan dilakukan untuk setiap rekomendasi pada Soal 1.c sebagai berikut.

**R1. Kebijakan dan kerangka tata kelola TI**

| No. | Langkah perbaikan | Tujuan |
|---|---|---|
| 1 | Membentuk tim penyusun dan menunjuk direksi sebagai sponsor. | Memastikan dukungan dan komitmen manajemen. |
| 2 | Menyusun rancangan kerangka manajemen TI serta kebijakan dan SOP TI prioritas. | Menyediakan aturan main tertulis yang selaras dengan tujuan bisnis. |
| 3 | Mengesahkan kebijakan melalui keputusan direksi. | Memberikan kekuatan formal agar kebijakan wajib dipatuhi. |
| 4 | Menyosialisasikan kebijakan dan menyimpannya di repositori yang dapat diakses personel. | Memastikan seluruh personel memahami dan menjalankan kebijakan. |

**R2. Struktur organisasi, peran, dan tanggung jawab**

| No. | Langkah perbaikan | Tujuan |
|---|---|---|
| 1 | Menyusun bagan organisasi TI dan uraian pekerjaan setiap jabatan. | Memperjelas posisi dan tugas setiap personel. |
| 2 | Menyusun matriks RACI untuk proses TI prioritas. | Memastikan setiap proses memiliki satu penanggung jawab akhir (*Accountable*). |
| 3 | Menetapkan pemilik data dan sistem ERP. | Memperjelas pihak yang berwenang atas data dan perubahan sistem ERP. |
| 4 | Menyusun matriks kompetensi dan melaksanakan pelatihan sesuai kesenjangan. | Memastikan personel mampu menjalankan tanggung jawabnya. |

**R3. Formalisasi pengambilan keputusan TI**

| No. | Langkah perbaikan | Tujuan |
|---|---|---|
| 1 | Membentuk komite pengarah TI melalui surat keputusan direksi. | Menyediakan forum resmi pengambilan keputusan TI. |
| 2 | Menetapkan jenis keputusan dan batas kewenangan setiap tingkat jabatan. | Menghindari keputusan yang diambil oleh pihak yang tidak berwenang. |
| 3 | Menggunakan format baku usulan, notulen, dan daftar keputusan. | Memastikan setiap keputusan terdokumentasi dan dapat ditelusuri. |
| 4 | Mengomunikasikan keputusan kepada pihak terkait. | Memastikan keputusan dipahami dan dilaksanakan. |

**R4. Standar evaluasi kinerja layanan dan perbaikan berkelanjutan**

| No. | Langkah perbaikan | Tujuan |
|---|---|---|
| 1 | Menyusun katalog layanan TI dan SLA layanan ERP bersama pengguna. | Menyepakati standar layanan yang diharapkan bisnis. |
| 2 | Menetapkan KPI, cara pengukuran, dan sumber datanya. | Menyediakan ukuran kinerja yang objektif. |
| 3 | Mengukur KPI secara rutin menggunakan catatan insiden dan pemantauan sistem. | Mengetahui pencapaian layanan secara aktual. |
| 4 | Melaksanakan tinjauan triwulanan dan menindaklanjuti hasilnya. | Memastikan kelemahan diperbaiki secara berkelanjutan. |

**R5. Transparansi anggaran dan kinerja TI**

| No. | Langkah perbaikan | Tujuan |
|---|---|---|
| 1 | Menyusun anggaran TI per kategori biaya dan per layanan. | Memudahkan penelusuran penggunaan anggaran. |
| 2 | Menyusun format baku laporan realisasi anggaran dan pencapaian KPI. | Menyeragamkan informasi yang dilaporkan. |
| 3 | Membangun dasbor kinerja dan anggaran TI. | Memudahkan direksi dan stakeholder memantau kondisi TI. |
| 4 | Menyampaikan laporan bulanan kepada direksi dan stakeholder. | Meningkatkan akuntabilitas dan kepercayaan stakeholder. |

Implementasi dilakukan secara bertahap: (1) R1 dan R2 sebagai fondasi pada bulan 1–3, (2) R3 pada bulan 3–4, (3) R4 dan R5 pada bulan 4–6, kemudian (4) pemantauan dan audit internal secara berkala. Pendekatan bertahap ini bertujuan agar perbaikan tidak hanya menghasilkan dokumen formal, tetapi juga membentuk kebiasaan kerja yang konsisten dan terukur.

## Soal 2.b. Target Terukur untuk Keberlanjutan Setelah Pelaksanaan Rekomendasi

Untuk memastikan perbaikan tata kelola TI berkelanjutan, PT Digital Nusantara perlu menetapkan target yang spesifik, terukur, dapat dicapai, relevan, dan memiliki batas waktu (*SMART*). Target berikut merupakan usulan untuk perusahaan, bukan angka baku yang diwajibkan COBIT 2019.

| No. | Rekomendasi | Indikator keberhasilan | Target terukur | Frekuensi evaluasi |
|---|---|---|---|---|
| 1 | R1 | Dokumentasi kebijakan TI | 100% kebijakan dan SOP TI prioritas disahkan dan disosialisasikan dalam 3 bulan, serta ditinjau ulang minimal sekali setahun. | Setiap 6 bulan |
| 2 | R1 | Kepatuhan terhadap SOP | Minimal 90% sampel aktivitas TI yang diperiksa sesuai SOP pada akhir tahun pertama. | Setiap 3 bulan |
| 3 | R2 | Kejelasan tanggung jawab | 100% proses TI prioritas memiliki matriks RACI yang disahkan, dan 100% data serta modul ERP memiliki pemilik yang ditetapkan dalam 3 bulan. | Setiap 6 bulan |
| 4 | R2 | Kompetensi personel TI | 100% personel TI mengikuti pelatihan sesuai kesenjangan kompetensi dalam 12 bulan. | Setiap 6 bulan |
| 5 | R3 | Formalitas keputusan TI | 100% keputusan TI strategis (pengembangan ERP, anggaran, prioritas proyek) tercatat dalam notulen komite pengarah TI mulai bulan ke-4, dengan rapat komite minimal sekali sebulan. | Setiap 3 bulan |
| 6 | R4 | Ketersediaan ERP | Minimal 99,5% per bulan, di luar pemeliharaan terjadwal yang telah disepakati. | Setiap bulan |
| 7 | R4 | Penyelesaian insiden | Minimal 90% insiden prioritas tinggi diselesaikan dalam 4 jam dan insiden prioritas sedang dalam 1 hari kerja. | Setiap bulan |
| 8 | R4 | Tindak lanjut evaluasi dan audit | Minimal 90% tindakan perbaikan yang jatuh tempo diselesaikan dan diverifikasi efektivitasnya. | Setiap 3 bulan |
| 9 | R5 | Transparansi laporan | 100% laporan realisasi anggaran dan kinerja TI disampaikan kepada direksi paling lambat tanggal 10 bulan berikutnya, dengan selisih anggaran dan realisasi di atas 10% disertai penjelasan. | Setiap bulan |
| 10 | Semua | *Capability level* APO01 | Naik dari level hasil audit awal menjadi minimal level 2 dalam 12 bulan dan level 3 dalam 24 bulan. | Setiap tahun |

Target tersebut perlu ditinjau kembali setelah perusahaan mengetahui kondisi awal melalui audit. Misalnya, target ketersediaan ERP sebesar 99,5% harus disesuaikan dengan kebutuhan bisnis, kemampuan infrastruktur, dan hasil pengukuran awal.

Pengukuran ketersediaan ERP dapat menggunakan rumus:

**Ketersediaan = (Waktu operasional aktual ÷ Total waktu operasional yang direncanakan) × 100%**

Sebagai contoh, apabila waktu operasional yang direncanakan adalah 720 jam per bulan, target ketersediaan 99,5% berarti waktu gangguan yang diperbolehkan maksimal 3,6 jam per bulan, dengan asumsi waktu pemeliharaan terjadwal telah dikeluarkan dari perhitungan.

Agar target tersebut berkelanjutan, perusahaan perlu melakukan beberapa tindakan berikut.

1. **Menetapkan penanggung jawab KPI.** Setiap indikator harus memiliki pihak yang bertanggung jawab mengumpulkan data, melakukan pengukuran, dan menyampaikan laporan.
2. **Menyimpan bukti pengukuran.** Laporan kinerja, realisasi anggaran, catatan insiden, notulen komite, dan hasil audit harus terdokumentasi agar dapat diverifikasi.
3. **Melaksanakan evaluasi berkala.** Komite pengarah TI meninjau pencapaian target, mengidentifikasi penyimpangan, dan menetapkan tindakan korektif.
4. **Memastikan efektivitas perbaikan.** Temuan tidak dianggap selesai hanya karena tindakan telah dilaksanakan, tetapi harus diverifikasi untuk memastikan penyebab masalah telah ditangani.
5. **Menilai ulang *capability level* setiap tahun.** Hasil penilaian menjadi dasar penetapan target tahun berikutnya.

Dengan mekanisme tersebut, keberhasilan perbaikan tata kelola TI dapat dinilai berdasarkan bukti dan pencapaian target, bukan hanya berdasarkan kelengkapan dokumen.

## Kesimpulan

Penerapan APO01 dalam COBIT 2019 membantu PT Digital Nusantara membangun kerangka manajemen TI yang terstruktur melalui penetapan kebijakan, struktur dan peran, mekanisme pengambilan keputusan, serta evaluasi dan perbaikan berkelanjutan. Objektif pendukung APO06, APO09, MEA01, dan EDM05 memperkuat pengelolaan anggaran, tingkat layanan, pemantauan kinerja, dan transparansi kepada stakeholder.

Keberhasilan perbaikan bergantung pada komitmen manajemen, pelaksanaan kebijakan secara konsisten, pengukuran kinerja berdasarkan indikator yang jelas, dan evaluasi berkelanjutan. Dengan demikian, tata kelola TI diharapkan menjadi lebih transparan, akuntabel, efektif, dan selaras dengan tujuan bisnis perusahaan.

## Referensi

1. ISACA. (2018). *COBIT 2019 Framework: Introduction and Methodology*. ISACA. (Capability level dan rating, hlm. 38–39.)
2. ISACA. (2018). *COBIT 2019 Framework: Governance and Management Objectives*. ISACA. (EDM05 hlm. 49; APO01 hlm. 55–63; APO06 hlm. 93; APO09 hlm. 113; MEA01 hlm. 273.)
3. ISACA. Informasi dan sumber resmi COBIT 2019: https://www.isaca.org/resources/cobit
