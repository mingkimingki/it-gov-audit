# Contoh Format Jawaban UTS Information Technology Audit (PJ0063)

Panduan **cara menyusun** jawaban soal UTS APO01 – COBIT 2019. Berkas ini
**bukan** kunci jawaban: contoh di bagian 3 memakai kasus fiktif lain
(Universitas Cendekia Raya), dan pemetaan praktiknya sengaja **berbeda** dari
kasus PT Digital Nusantara. Tirulah bentuk dan alurnya, bukan isinya.

Istilah, daftar 11 praktik APO01, dan peta halaman PDF ada di
[memahami-soal-uts.md](memahami-soal-uts.md). Singkatan rujukan sama:

- **[GMO]** = *COBIT 2019 Framework: Governance and Management Objectives*
- **[I&M]** = *COBIT 2019 Framework: Introduction and Methodology*

---

## 1. Prinsip utama: satu rantai

Kelima butir soal saling menyambung. Masalah yang ditemukan di 1a harus
terbawa sampai menjadi target di 2b:

```
M1..Mn (1a) ──► tahapan audit (1b) ──► R1..Rn (1c) ──► langkah & tujuan (2a) ──► target (2b)
```

Beri nomor masalah **M1, M2, …** dan rekomendasi **R1, R2, …**, lalu pakai
nomor yang sama di semua butir.

---

## 2. Cara menjawab per butir

### Langkah 0 – Bedah kasus (di kertas buram)

Garis bawahi setiap keluhan di studi kasus dan beri nomor. Kasus ujian
memuat sekitar enam gejala:

| No | Gejala di kasus |
|---|---|
| M1 | kebijakan tata kelola TI belum terdokumentasi |
| M2 | tugas & tanggung jawab divisi TI belum jelas |
| M3 | keputusan TI informal |
| M4 | belum ada standar evaluasi kinerja layanan TI |
| M5 | kurang transparan: pelaporan anggaran & performa layanan |
| M6 | ERP sudah jalan, tetapi pemilik data/sistemnya tidak disebut |

M6 tidak tertulis eksplisit di kasus. Jika dipakai, sebut sebagai
**asumsi** atau temuan tambahan.

### 1a – Masalah → praktik APO01 → alasan

Pakai tabel tiga kolom:

| Masalah | Praktik COBIT | Alasan (1 kalimat) |
|---|---|---|

- Buka dengan kalimat asumsi: *"subdomain" = praktik manajemen APO01.xx*.
- Cocokkan kata kunci gejala dengan nama praktik (lihat bagian 3
  [memahami-soal-uts.md](memahami-soal-uts.md)). Satu masalah boleh
  memetakan ke dua praktik.
- Untuk masalah yang tidak cukup dijawab APO01 (mis. transparansi anggaran
  dan performa), pertimbangkan objektif lain seperti EDM05, MEA01, atau
  APO06. Inilah gunanya frasa "subdomain lainnya" di soal 1c. Tulis
  alasannya.

### 1b – Tahapan audit, khusus untuk kasus

Pakai kerangka 8 tahap (bagian 6 [memahami-soal-uts.md](memahami-soal-uts.md)),
tetapi **isi setiap tahap dengan hal spesifik perusahaan**: dokumen yang
dicari, narasumber, sistem yang diamati. Contoh bentuk:

> 3. Pengumpulan bukti: wawancara kepala divisi TI dan direksi; telaah
>    dokumen (kebijakan TI, SK struktur, uraian jabatan, notulen keputusan
>    TI); observasi penggunaan ERP.

Yang menaikkan nilai:

- Menyebut penilaian **capability level** dengan rating
  **Fully / Largely / Partially / Not** ([I&M] hlm. 39).
- Menyebut **perkiraan kondisi** (mis. level 1) dan **target** (mis. level
  3); selisihnya = gap.
- Diagram alur kecil (kotak dan panah).

### 1c – Rekomendasi, satu per masalah

Format per butir:

> **R1 (untuk M1, APO01.xx):** [kata kerja] + [apa] + [oleh siapa].

Pakai kata kerja tindakan (*menyusun dan mengesahkan…*, *membentuk…*,
*menetapkan…*). Hindari rekomendasi umum seperti "meningkatkan tata
kelola". Setiap rekomendasi harus menjawab **sebab** masalahnya.

### 2a – Langkah dan tujuan tiap rekomendasi

> **R1** – Langkah: (1) … (2) … (3) …
> Tujuan: …

Urutan logis: bentuk tim → susun draf → sahkan → sosialisasikan → terapkan
→ evaluasi. Posisi Anda di soal 2 adalah **pendamping**, jadi boleh
menyebut siapa yang mengerjakan tiap langkah.

### 2b – Target terukur (SMART)

| Rek. | Indikator | Target | Tenggat | Dipantau oleh / frekuensi |
|---|---|---|---|---|

- Ide indikator: **Example Metrics** di tiap praktik APO01 ([GMO] hlm.
  55–60), mis. *frequency of policy review*, *percent of stakeholders who
  understand policies*, *number of formal sign-offs*.
- Unsur *sustainability*:
  - **siklus berulang** (kebijakan ditinjau tiap tahun, laporan bulanan);
  - **kenaikan capability level** bertahap (mis. 1 → 2 → 3);
  - **audit ulang** berkala.

---

## 3. Contoh lengkap: Universitas Cendekia Raya (fiktif)

> Universitas Cendekia Raya memakai Sistem Informasi Akademik (SIAKAD).
> Data nilai sering diubah tanpa jelas siapa yang berwenang menyetujui.
> Keputusan rektorat untuk mengganti modul SIAKAD tidak pernah disampaikan
> ke fakultas, sehingga fakultas kaget saat sistem berubah. Staf TI hanya
> terampil di jaringan, padahal kebutuhan utama adalah pengelolaan basis
> data dan keamanan aplikasi.

### 1a. Identifikasi masalah dan praktik

*Asumsi: "subdomain" = praktik manajemen APO01.xx.*

| No | Masalah | Praktik | Alasan |
|---|---|---|---|
| M1 | Data nilai diubah tanpa kejelasan pihak yang berwenang | APO01.07 | Pemilik data dan sistem SIAKAD belum ditetapkan, jadi tidak ada yang berwenang menyetujui perubahan. |
| M2 | Keputusan rektorat tidak sampai ke fakultas | APO01.02 | Tujuan, arah, dan keputusan TI tidak dikomunikasikan ke pihak terdampak. |
| M3 | Keterampilan staf TI tidak sesuai kebutuhan | APO01.08 | Kompetensi target staf TI belum didefinisikan. Untuk pelatihan dan rekrutmen dibantu **APO07** (Managed Human Resources). |

### 1b. Tahapan audit

1. **Perencanaan** – ruang lingkup APO01.02, .07, .08; kriteria COBIT 2019;
   narasumber: Wakil Rektor, Kepala UPT TI, Kaprodi, operator SIAKAD.
2. **Pemahaman organisasi** – struktur universitas, alur input nilai di
   SIAKAD, alur keputusan di rektorat.
3. **Pengumpulan bukti** – telaah SK pengelola SIAKAD, log perubahan nilai,
   notulen rapat rektorat, surat edaran ke fakultas, uraian jabatan staf TI.
   Kuesioner disusun dari aktivitas tiap praktik di [GMO].
4. **Penilaian capability** – tiap aktivitas diberi rating F/L/P/N;
   perkiraan kondisi saat ini level 1.
5. **Target & gap** – target level 3, gap 2 level.
6. **Analisis temuan** – contoh M1: kondisi (nilai diubah tanpa
   persetujuan) – kriteria (APO01.07) – sebab (tidak ada pemilik data) –
   akibat (integritas nilai diragukan).
7. **Pelaporan** – laporan dan rekomendasi kepada rektor.
8. **Tindak lanjut** – pemantauan tiap 3 bulan.

### 1c. Rekomendasi

- **R1 (M1, APO01.07):** Rektor menetapkan Wakil Rektor Akademik sebagai
  pemilik data nilai lewat SK, dan UPT TI sebagai pengelola teknis sistem.
- **R2 (M2, APO01.02):** UPT TI menyusun rencana komunikasi keputusan TI
  (saluran, frekuensi, sasaran pesan).
- **R3 (M3, APO01.08 + APO07):** UPT TI dan bagian SDM menyusun matriks
  kompetensi staf TI beserta rencana pelatihannya.

### 2a. Langkah dan tujuan

**R1**
- Langkah: (1) inventarisasi data di SIAKAD; (2) usulkan pemilik tiap jenis
  data; (3) terbitkan SK rektor; (4) terapkan alur persetujuan perubahan
  nilai di SIAKAD.
- Tujuan: setiap perubahan nilai punya penanggung jawab dan jejak
  persetujuan.

**R2**
- Langkah: (1) petakan pihak yang terdampak keputusan TI; (2) tetapkan
  saluran (surat edaran, rapat koordinasi bulanan); (3) wajibkan
  pemberitahuan minimal 30 hari sebelum perubahan sistem.
- Tujuan: fakultas mengetahui dan siap menghadapi perubahan sebelum
  terjadi.

**R3**
- Langkah: (1) tentukan kompetensi yang dibutuhkan (basis data, keamanan
  aplikasi); (2) ukur kompetensi staf saat ini; (3) susun rencana pelatihan
  dan sertifikasi; (4) evaluasi tiap tahun.
- Tujuan: kemampuan staf TI sesuai dengan kebutuhan sistem.

### 2b. Target terukur

| Rek. | Indikator | Target | Tenggat | Dipantau oleh / frekuensi |
|---|---|---|---|---|
| R1 | % perubahan nilai yang punya persetujuan pemilik data | 100% | Juni 2027 | Audit internal, tiap semester |
| R2 | % perubahan sistem yang diumumkan ≥30 hari sebelumnya | 100% | Maret 2027 | UPT TI, laporan bulanan |
| R3 | % staf TI yang memenuhi matriks kompetensi | ≥80% | Desember 2027 | Bagian SDM, tiap tahun |
| Semua | Capability level APO01.02, .07, .08 | 1 → 2 (2027), 2 → 3 (2028) | 2028 | Audit ulang tiap tahun |

### Yang perlu diperhatikan dari contoh

- Nomor **M1–M3 dan R1–R3 konsisten** dari 1a sampai 2b.
- **Setiap butir menyebut kode praktik.**
- **Tahapan audit spesifik**: dokumen dan narasumber nyata, bukan teori
  umum.
- **Sustainability** lewat siklus pemantauan, kenaikan capability level
  bertahap, dan audit ulang.

Kasus ujian punya sekitar enam gejala, jadi tabel dan butir Anda akan
kira-kira dua kali lebih panjang dari contoh ini.

---

## 4. Catatan ketentuan ujian

- **Arti coretan di lembar soal.** Pilihan yang tidak berlaku dicoret:
  Sifat Ujian **Terbuka** (~~Tertutup~~); gadget/kalkulator **Tidak
  diizinkan** (~~Diizinkan~~); keterangan "Open Book, Bukan Open Gadget".
  Coretan ini hilang bila PDF soal dibaca sebagai teks biasa.
- **Rujukan PDF perlu dicetak.** Jika gadget dilarang saat mengerjakan,
  cetak halaman yang perlu: [GMO] hlm. 55–63, [I&M] hlm. 21–22 dan 38–40,
  serta [memahami-soal-uts.md](memahami-soal-uts.md).
- **Gadget untuk unggah.** Jawaban ditulis tangan lalu diunggah sebagai
  .png, jadi HP wajarnya dipakai sesudah selesai menulis. Bila ragu,
  konfirmasikan ke dosen.
- **Perkiraan panjang jawaban** (kertas folio/A4 bergaris):

  | Kondisi | Total | Per butir |
  |---|---|---|
  | Dibatasi 75 menit | 4–5 halaman | ¾–1 halaman |
  | Di rumah, tanpa batas waktu | 6–8 halaman | 1–2 halaman |

  Pada batas 75 menit, sisihkan 7–10 menit untuk memotret dan mengunggah.

### Cek akhir sebelum menyalin ke kertas

- [ ] M1–Mn muncul dengan nomor yang sama di 1a, 1c, 2a, dan 2b.
- [ ] Setiap rekomendasi menyebut kode praktik COBIT-nya.
- [ ] Setiap target memuat angka dan tenggat.
- [ ] Asumsi ditulis eksplisit: arti "subdomain" dan objektif di luar APO01
      yang dipakai.
- [ ] Nama, NIM, dan nomor halaman ada di setiap lembar.
- [ ] Tinta gelap, foto di tempat terang.
