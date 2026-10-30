# Jawaban UTS IT Audit (PJ0063) – Versi Ringkas Tulis Tangan

Studi kasus: PT Digital Nusantara · Kerangka: COBIT 2019, APO01 (*Managed I&T Management Framework*)

Asumsi: subdomain = praktik APO01.xx; subdomain lain = objektif COBIT lain (APO06, APO09, MEA01, EDM05).

## 1a. Masalah dan subdomain (20)

| No. | Masalah | Subdomain |
|---|---|---|
| 1 | Kebijakan tata kelola TI belum terdokumentasi | APO01.01 rancang sistem manajemen TI; APO01.09 kebijakan & prosedur |
| 2 | Tugas & tanggung jawab divisi TI belum jelas | APO01.04 struktur organisasi; APO01.05 peran & tanggung jawab |
| 3 | Keputusan TI informal | APO01.04 struktur & hak keputusan; APO01.02 komunikasi keputusan |
| 4 | Belum ada standar evaluasi layanan TI | APO01.03 proses; APO01.11 perbaikan berkelanjutan; + APO09 SLA, MEA01 pemantauan kinerja |
| 5 | Pelaporan anggaran & kinerja tidak transparan | APO01.02; APO01.10 alat/dasbor; + APO06 anggaran, MEA01 laporan kinerja, EDM05 transparansi ke stakeholder |

Perlu diverifikasi: APO01.07 (pemilik data/sistem ERP) dan APO01.08 (kompetensi).

## 1b. Tahapan audit (20)

1. **Perencanaan**: tujuan, ruang lingkup (praktik APO01 di 1a), kriteria (aktivitas APO01 COBIT 2019), tim, jadwal, narasumber (berdasarkan RACI).
2. **Pemahaman organisasi**: strategi, struktur, proses bisnis, peran ERP.
3. **Pengumpulan bukti**: wawancara, kuesioner, observasi, telaah dokumen (kebijakan, bagan organisasi, notulen, laporan anggaran, catatan insiden).
4. **Penilaian kapabilitas**: setiap aktivitas diberi rating F (>85%), L (50–85%), P (15–50%), atau N (<15%), lalu ditentukan level saat ini (0–5).
5. **Level target & gap analysis**: misal target level 3; gap = target − saat ini.
6. **Analisis temuan**: kondisi – kriteria – sebab – akibat, diprioritaskan berdasarkan risiko.
7. **Laporan, rekomendasi, tindak lanjut**: dilaporkan ke manajemen, lalu dipantau pelaksanaannya.

## 1c. Rekomendasi (20)

- **R1 (masalah 1) Kebijakan TI** – APO01.01, APO01.09: susun kerangka & kebijakan TI, disahkan direksi, disosialisasikan.
- **R2 (masalah 2) Struktur & peran** – APO01.04, APO01.05 (+ APO01.07, APO01.08): bagan organisasi, uraian kerja, RACI, pemilik ERP, matriks kompetensi.
- **R3 (masalah 3) Formalkan keputusan** – APO01.04, APO01.02: bentuk komite pengarah TI; keputusan dicatat di notulen dan dikomunikasikan.
- **R4 (masalah 4) Standar evaluasi layanan** – APO01.03, APO01.11, APO09, MEA01: SLA ERP, KPI, tinjauan berkala & perbaikan.
- **R5 (masalah 5) Transparansi** – APO01.10, APO06, MEA01, EDM05: laporan bulanan anggaran vs realisasi + KPI, dasbor untuk direksi/stakeholder.

## 2a. Langkah & tujuan (20)

| Rek. | Langkah | Tujuan |
|---|---|---|
| R1 | Bentuk tim penyusun → susun kebijakan & SOP → sahkan direksi → sosialisasi | Aturan tertulis yang mengikat dan dipahami |
| R2 | Bagan organisasi & uraian kerja → RACI → tetapkan pemilik ERP → pelatihan sesuai gap | Tanggung jawab jelas, personel kompeten |
| R3 | SK komite pengarah TI → batas kewenangan → format notulen & daftar keputusan → komunikasikan | Keputusan resmi dan dapat ditelusuri |
| R4 | Katalog layanan & SLA → KPI & cara ukur → pengukuran rutin → tinjauan triwulan | Kinerja terukur dan terus diperbaiki |
| R5 | Anggaran per kategori → format laporan baku → dasbor → laporan bulanan ke direksi | Penggunaan anggaran akuntabel dan transparan |

Urutan: R1 + R2 (bulan 1–3) → R3 (bulan 3–4) → R4 + R5 (bulan 4–6) → pemantauan & audit internal.

## 2b. Target terukur / sustainability (20)

| Rek. | Target (SMART) | Evaluasi |
|---|---|---|
| R1 | 100% kebijakan & SOP prioritas disahkan dalam 3 bulan; ≥ 90% sampel aktivitas patuh SOP pada akhir tahun 1 | 3–6 bulan |
| R2 | 100% proses prioritas punya RACI & ERP punya pemilik dalam 3 bulan; 100% staf TI dilatih dalam 12 bulan | 6 bulan |
| R3 | 100% keputusan TI strategis tercatat di notulen komite mulai bulan ke-4; rapat komite ≥ 1×/bulan | 3 bulan |
| R4 | Ketersediaan ERP ≥ 99,5%/bulan (maks. downtime 3,6 jam dari 720 jam); ≥ 90% insiden prioritas tinggi selesai ≤ 4 jam | Bulanan |
| R5 | 100% laporan anggaran & kinerja diserahkan ke direksi ≤ tanggal 10 bulan berikutnya; selisih > 10% wajib dijelaskan | Bulanan |
| Semua | Capability APO01 naik ke level 2 (12 bulan) dan level 3 (24 bulan); ≥ 90% tindak lanjut temuan selesai tepat waktu | Tahunan |

Agar berkelanjutan: setiap KPI punya penanggung jawab, bukti pengukuran disimpan, komite meninjau setiap triwulan, efektivitas perbaikan diverifikasi, dan capability level dinilai ulang setiap tahun.
