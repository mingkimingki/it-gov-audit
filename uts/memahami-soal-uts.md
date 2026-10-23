# Memahami Soal UTS Information Technology Audit (PJ0063)

Bahan bacaan untuk memahami **maksud dan istilah** dalam soal UTS tentang
APO01 – COBIT 2019. Berkas ini menjelaskan konsep, **bukan** kunci jawaban.

Rujukan halaman mengacu ke dua PDF di folder `referensi/`:

- **[GMO]** = *COBIT 2019 Framework: Governance and Management Objectives*
- **[I&M]** = *COBIT 2019 Framework: Introduction and Methodology*

---

## 1. Gambaran besar

### Tata kelola TI vs manajemen TI

COBIT membedakan dua hal yang sering tercampur ([I&M] hlm. 13):

| | **Tata kelola (Governance)** | **Manajemen (Management)** |
|---|---|---|
| Siapa | Dewan direksi / pimpinan puncak | Manajer eksekutif, kepala divisi TI |
| Tugas | **Mengevaluasi** kebutuhan stakeholder, **mengarahkan** (menetapkan prioritas & keputusan), **memantau** kinerja | **Merencanakan, membangun, menjalankan, memantau** kegiatan sesuai arah dari tata kelola |
| Pertanyaan | "Apakah kita mengerjakan hal yang benar?" | "Apakah kita mengerjakannya dengan benar?" |

Analogi: tata kelola = pemilik rumah memutuskan "kita butuh dapur baru,
anggaran sekian, harus selesai Desember". Manajemen = kontraktor yang
merencanakan dan mengerjakan dapurnya.

### Audit TI

Audit TI = pemeriksaan **independen dan sistematis** untuk menilai apakah
pengelolaan TI sudah sesuai dengan standar/kriteria tertentu. Dalam soal ini
kriterianya adalah **COBIT 2019, objektif APO01**. Auditor membandingkan
**kondisi nyata** (apa yang terjadi di perusahaan) dengan **kriteria** (apa
yang seharusnya menurut COBIT), lalu menyimpulkan **kesenjangan** dan
memberi **rekomendasi**.

> Rumus sederhana temuan audit: **Kondisi** – **Kriteria** – **Sebab** – **Akibat** – **Rekomendasi**.

---

## 2. Mengenal COBIT 2019

**COBIT** (*Control Objectives for Information and Related Technologies*)
adalah kerangka kerja tata kelola dan manajemen TI terbitan **ISACA**. Versi
2019 berisi **40 objektif** yang dikelompokkan ke **5 domain**
([I&M] hlm. 21, Figure 4.2):

| Kode | Kepanjangan | Arti sederhana | Jumlah |
|---|---|---|---|
| **EDM** | Evaluate, Direct and Monitor | Tugas **tata kelola** (pimpinan) | 5 |
| **APO** | Align, Plan and Organize | **Menyelaraskan, merencanakan, mengorganisasi** TI | 14 |
| **BAI** | Build, Acquire and Implement | **Membangun/membeli dan menerapkan** solusi | 11 |
| **DSS** | Deliver, Service and Support | **Menjalankan layanan** sehari-hari | 6 |
| **MEA** | Monitor, Evaluate and Assess | **Memantau dan menilai** kinerja & kepatuhan | 4 |

EDM = wilayah *governance*; APO, BAI, DSS, MEA = wilayah *management*.

### Cara membaca kode

```
APO01.05
│  │  └─ 05 = praktik ke-5 (management practice)
│  └──── 01 = objektif ke-1 di domain itu
└─────── APO = domain Align, Plan and Organize
```

- **APO01** = satu *objektif* (dalam soal disebut "domain APO01").
- **APO01.05** = satu *praktik manajemen* di dalam APO01.
- Di bawah tiap praktik ada **aktivitas** bernomor (1, 2, 3, …), masing-masing
  diberi **capability level** (lihat bagian 4).

> **Catatan istilah di soal.** Soal memakai kata "domain APO01" dan
> "subdomain". Dalam istilah resmi COBIT, APO01 adalah *objektif* dan
> APO01.01–APO01.11 adalah *praktik manajemen*. Jadi "subdomain" di soal
> paling mungkin berarti **praktik APO01.xx**. Soal 1c juga menyebut
> "subdomain lainnya", yang bisa berarti praktik APO01 lain **atau** objektif
> lain yang terkait (mis. EDM05, MEA01). Jika ragu, sebutkan asumsi Anda di
> jawaban.

### Tujuh komponen sistem tata kelola

Menurut COBIT, tata kelola TI yang baik dibangun dari 7 jenis "bahan"
([I&M] hlm. 21–22; tiap objektif di [GMO] dibahas per komponen ini):

1. **Proses** – urutan kegiatan (praktik & aktivitas)
2. **Struktur organisasi** – unit, komite, jabatan
3. **Prinsip, kebijakan, dan prosedur** – aturan tertulis
4. **Informasi** – laporan, dokumen, data yang mengalir antarproses
5. **Budaya, etika, dan perilaku**
6. **Orang, keterampilan, dan kompetensi**
7. **Layanan, infrastruktur, dan aplikasi** – mis. sistem ERP, alat pemantauan

---

## 3. APO01 dengan bahasa sehari-hari

**APO01 – Managed I&T Management Framework** ([GMO] hlm. 55–63)

- **Deskripsi:** merancang sistem manajemen TI perusahaan berdasarkan tujuan
  perusahaan, lalu menerapkan semua komponennya.
- **Tujuan (purpose):** punya **cara mengelola TI yang konsisten**, mencakup
  proses, struktur organisasi, peran & tanggung jawab, kebijakan & prosedur,
  keterampilan, budaya, serta layanan dan aplikasi.

Singkatnya, APO01 menjawab: **"Apakah perusahaan sudah punya 'aturan main'
yang jelas dan tertulis untuk mengelola TI?"**

### Sebelas praktik APO01

| Kode | Nama resmi | Artinya kurang lebih | Contoh bukti yang dicari auditor |
|---|---|---|---|
| APO01.01 | Design the management system for enterprise I&T | Merancang "kerangka" pengelolaan TI yang cocok dengan visi & strategi perusahaan | Dokumen kerangka/model tata kelola TI yang disahkan |
| APO01.02 | Communicate management objectives, direction and decisions made | Menyampaikan tujuan, arah, dan keputusan TI ke seluruh pihak terkait | Notulen, surat edaran, sosialisasi |
| APO01.03 | Implement management processes (to support the achievement of governance and management objectives) | Menjalankan proses-proses manajemen TI secara nyata | Prosedur yang dipakai, catatan pelaksanaan |
| APO01.04 | Define and implement the organizational structures | Menentukan struktur: unit TI, komite pengarah TI, siapa memutuskan apa | Bagan organisasi, SK pembentukan komite |
| APO01.05 | Establish roles and responsibilities | Menjelaskan tugas dan wewenang tiap peran | Uraian jabatan (job description), matriks RACI |
| APO01.06 | Optimize the placement of the IT function | Menempatkan fungsi TI di posisi organisasi yang tepat (mis. langsung di bawah direksi) | Analisis posisi divisi TI |
| APO01.07 | Define information (data) and system ownership | Menetapkan siapa "pemilik" tiap data dan sistem | Daftar pemilik data/sistem |
| APO01.08 | Define target skills and competencies | Menentukan keterampilan yang dibutuhkan staf TI | Matriks kompetensi, rencana pelatihan |
| APO01.09 | Define and communicate policies and procedures | Membuat dan menyosialisasikan kebijakan & prosedur TI | Dokumen kebijakan TI yang disahkan dan dikomunikasikan |
| APO01.10 | Define and implement infrastructure, services and applications to support the governance and management system | Menyediakan alat pendukung tata kelola (mis. dasbor, alat pelaporan) | Daftar alat/aplikasi pendukung |
| APO01.11 | Manage continual improvement of the I&T management system | Terus mengevaluasi dan memperbaiki cara mengelola TI | Laporan evaluasi berkala, rencana perbaikan |

Setiap praktik di [GMO] juga mencantumkan **contoh metrik** (ukuran
keberhasilan). Contoh untuk APO01.01: *jumlah persetujuan formal oleh
struktur tata kelola* ([GMO] hlm. 56). Metrik-metrik ini berguna sebagai
inspirasi saat menyusun **target terukur**.

---

## 4. Kamus istilah

| Istilah | Penjelasan |
|---|---|
| **Stakeholder** | Pihak yang berkepentingan: direksi, pemegang saham, kepala divisi, pengguna, pelanggan, regulator. |
| **ERP** (*Enterprise Resource Planning*) | Sistem terpadu untuk mengelola keuangan, persediaan, penjualan, SDM, dsb. dalam satu aplikasi. |
| **Kebijakan (policy)** | Aturan tingkat tinggi yang disahkan pimpinan ("apa yang harus/tidak boleh"). |
| **Prosedur** | Langkah-langkah rinci untuk menjalankan kebijakan ("bagaimana caranya"). |
| **Tata kelola informal** | Keputusan diambil tanpa mekanisme resmi: tanpa komite, tanpa dokumen, tanpa kriteria jelas. |
| **RACI** | Matriks peran: **R**esponsible (yang mengerjakan), **A**ccountable (penanggung jawab akhir, hanya satu orang), **C**onsulted (dimintai pendapat), **I**nformed (diberi tahu). [GMO] mencantumkan RACI untuk tiap praktik. |
| **Capability level (0–5)** | Tingkat kemampuan suatu **proses** ([I&M] hlm. 38–39): **0** tidak ada/tidak lengkap; **1** dikerjakan seadanya, intuitif; **2** dikerjakan dengan aktivitas dasar yang lengkap; **3** terdefinisi & lebih terorganisasi, memakai aset organisasi (mis. standar dan prosedur baku); **4** diukur secara kuantitatif; **5** terus diperbaiki (continuous improvement). |
| **Rating capability** | Seberapa jauh suatu level tercapai: **Fully** (>85%), **Largely** (50–85%), **Partially** (15–50%), **Not** (<15%) ([I&M] hlm. 39). |
| **Maturity level** | Mirip capability level, tetapi untuk **kumpulan** objektif (focus area), bukan satu proses ([I&M] hlm. 39–40). |
| **Gap analysis** | Membandingkan level **saat ini** (as-is) dengan level **target** (to-be). Selisihnya = *gap* yang harus ditutup. |
| **Temuan audit** | Hasil pemeriksaan yang menunjukkan ketidaksesuaian kondisi dengan kriteria. |
| **Bukti audit** | Dokumen, hasil wawancara, observasi, atau data yang mendukung temuan. |
| **Rekomendasi** | Saran perbaikan yang menjawab **sebab** dari temuan. |
| **KPI / metrik** | Ukuran angka untuk menilai kinerja (mis. % layanan sesuai SLA). |
| **SLA** (*Service Level Agreement*) | Kesepakatan tertulis tentang standar layanan (mis. sistem tersedia 99,5%, gangguan ditangani < 4 jam). |
| **Transparansi** | Stakeholder bisa melihat dengan jelas penggunaan anggaran dan kinerja TI melalui laporan rutin. |
| **Continual improvement** | Perbaikan terus-menerus secara berkala, bukan sekali jadi. |
| **Sustainability (dalam soal)** | Hasil perbaikan **bertahan** dan terus berjalan setelah proyek pendampingan selesai, bukan kembali ke kebiasaan lama. |
| **Goals cascade** | Rantai yang menurunkan kebutuhan stakeholder → tujuan perusahaan (EG) → tujuan penyelarasan TI (AG) → objektif COBIT ([I&M] hlm. 28–32). |
| **EG / AG** | *Enterprise Goal* / *Alignment Goal*. APO01 mendukung antara lain EG11 (kepatuhan pada kebijakan internal) dan AG11 ([GMO] hlm. 55). |

---

## 5. Membedah soal

### Kata kerja dalam soal = apa yang diminta

| Soal | Kata kunci | Yang diminta |
|---|---|---|
| **1a** | *Identifikasikan* permasalahan … *pilihlah* subdomain | Daftar masalah dari studi kasus, lalu **dicocokkan** dengan praktik COBIT yang relevan, disertai alasan singkat. |
| **1b** | *Jelaskan tahapan audit* | **Urutan langkah** audit dari awal sampai akhir, khusus untuk menilai APO01 di perusahaan ini. |
| **1c** | *Berikan rekomendasi* … berdasarkan hasil analisis | Saran perbaikan yang **menjawab masalah di 1a**, dikaitkan dengan praktik COBIT yang dipilih. |
| **2a** | *Langkah-langkah perbaikan dan tujuan* tiap rekomendasi | Untuk **setiap** rekomendasi 1c: apa langkah konkretnya (urut) dan apa tujuannya. |
| **2b** | *Target terukur* … *sustainability* | Angka sasaran yang bisa dicek (lihat bagian 7) agar hasil perbaikan bertahan. |

### Alur soal saling menyambung

```
Studi kasus ──► 1a Masalah + praktik COBIT
                    │
                    ▼
               1b Cara mengaudit (memastikan masalah itu benar & seberapa parah)
                    │
                    ▼
               1c Rekomendasi (menjawab tiap masalah)
                    │
                    ▼
               2a Langkah & tujuan tiap rekomendasi
                    │
                    ▼
               2b Target terukur agar perbaikan berkelanjutan
```

Konsekuensinya: jumlah dan urutan butir di 1a, 1c, 2a, 2b sebaiknya
**konsisten**, sehingga pembaca bisa menelusuri satu masalah dari awal sampai
targetnya.

### Kalimat studi kasus = petunjuk

Setiap kalimat keluhan di studi kasus adalah "gejala". Tugas Anda di 1a adalah
mencari komponen tata kelola mana yang lemah. Bantu diri dengan pertanyaan:

| Kalimat di kasus | Pertanyaan bantu |
|---|---|
| "belum memiliki kebijakan tata kelola TI yang terdokumentasi" | Komponen mana yang membahas aturan tertulis? |
| "pembagian tugas dan tanggung jawab divisi TI masih belum jelas" | Praktik mana tentang struktur dan peran? Alat apa yang biasa dipakai untuk memetakan peran? |
| "pengambilan keputusan TI dilakukan secara informal" | Siapa yang seharusnya memutuskan, lewat forum apa, dan bagaimana keputusannya dikomunikasikan? |
| "belum tersedia standar evaluasi kinerja layanan TI" | Praktik mana tentang proses dan perbaikan berkelanjutan? Ukuran apa yang belum ada? |
| "kurangnya transparansi … pelaporan anggaran dan performa layanan" | Apakah ini cukup dijawab APO01 saja, atau perlu objektif lain (EDM, MEA, APO lain)? |
| "menerapkan sistem ERP" | Siapa pemilik data dan sistem ERP? |

---

## 6. Tahapan audit secara umum

Kerangka umum yang biasa dipakai (sesuaikan dengan APO01 saat menjawab 1b):

1. **Perencanaan** – menetapkan tujuan, ruang lingkup (objektif & praktik
   yang diaudit), kriteria (COBIT 2019), jadwal, tim, dan pihak yang akan
   diwawancarai.
2. **Pemahaman organisasi** – mempelajari profil perusahaan, struktur, proses
   bisnis, dan sistem (ERP).
3. **Pengumpulan bukti** – wawancara, kuesioner, telaah dokumen, observasi.
   Daftar pertanyaan disusun dari **aktivitas** di [GMO].
4. **Penilaian capability level** – menilai tiap aktivitas (Fully / Largely
   / Partially / Not), lalu menentukan level saat ini.
5. **Penetapan target & gap analysis** – menentukan level yang diharapkan,
   lalu menghitung selisihnya.
6. **Analisis temuan** – menyusun temuan (kondisi, kriteria, sebab, akibat).
7. **Pelaporan & rekomendasi** – menyampaikan hasil kepada manajemen.
8. **Tindak lanjut** – memantau apakah rekomendasi dijalankan.

---

## 7. Target terukur (SMART)

Target yang baik memenuhi **SMART**:

| Huruf | Arti | Pertanyaan |
|---|---|---|
| **S** | Specific | Apa persisnya yang dicapai? |
| **M** | Measurable | Diukur dengan angka/indikator apa? |
| **A** | Achievable | Realistis dengan sumber daya yang ada? |
| **R** | Relevant | Berkaitan dengan masalah/rekomendasi? |
| **T** | Time-bound | Kapan batas waktunya? |

**Contoh dari kasus lain** (sebuah rumah sakit, bukan PT Digital Nusantara):

- ❌ Kurang baik: "Rumah sakit meningkatkan keamanan data pasien."
- ✅ Baik: "Paling lambat Juni 2027, **100%** staf yang mengakses rekam medis
  elektronik telah mengikuti pelatihan keamanan data, dan jumlah insiden
  akses tanpa izin turun menjadi **0 kasus per triwulan**, dipantau lewat
  laporan triwulanan ke direksi."

Untuk **sustainability**, target biasanya juga mencakup **pengulangan
berkala**: frekuensi tinjauan (mis. ditinjau tiap tahun), frekuensi laporan
(mis. bulanan), dan kenaikan capability level dari waktu ke waktu.

---

## 8. Peta bacaan PDF

| Topik | Buku | Halaman |
|---|---|---|
| Governance vs management | [I&M] | 13 |
| Prinsip sistem tata kelola | [I&M] | 17 |
| Model inti COBIT: 5 domain, 40 objektif | [I&M] | 20–22 |
| Goals cascade (EG, AG) | [I&M] | 28–32 |
| Capability level, rating, maturity level | [I&M] | 38–40 |
| **APO01: deskripsi, tujuan, EG/AG, metrik** | [GMO] | **55** |
| **APO01: praktik & aktivitas (komponen proses)** | [GMO] | **56–60** |
| APO01: struktur organisasi (RACI) | [GMO] | 60–61 |
| APO01: arus informasi | [GMO] | 61–63 |
| APO01: keterampilan, kebijakan, budaya, layanan | [GMO] | 63 |

Tips membaca [GMO]: semua objektif memakai format yang sama (deskripsi →
tujuan → EG/AG → praktik + metrik + aktivitas → komponen lain). Setelah paham
APO01, Anda bisa membaca objektif lain (mis. EDM05, MEA01) dengan cepat.
