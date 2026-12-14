"""Gambar diagram EDM05 (alur proses, struktur organisasi, alur data, flowchart prosedur).

Salinan dari tugas2/tools/diagram.py untuk Revisi 01.

Jalankan dari folder tugas4/tata-kelola-revisi-01:
    ../../.venv/bin/python tools/diagram.py
Hasil PNG disimpan di draf/gambar/.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, FancyBboxPatch, Polygon, Rectangle

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "draf" / "gambar"

GARIS = "#333333"
WARNA = {
    "evaluasi": "#DCE8F5",
    "arahkan": "#E3F1E0",
    "pantau": "#FCEBD5",
    "netral": "#F2F2F2",
    "putih": "#FFFFFF",
    "lajur": "#F7F9FC",
}
plt.rcParams["font.family"] = "DejaVu Sans"


# ---------------------------------------------------------------- dasar

def kanvas(lebar, tinggi, xlim, ylim):
    fig, ax = plt.subplots(figsize=(lebar, tinggi))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def kotak(ax, x, y, w, h, teks="", warna="putih", ukuran=10, tebal=False, bulat=True):
    style = "round,pad=0,rounding_size=0.12" if bulat else "square,pad=0"
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle=style,
                                fc=WARNA[warna], ec=GARIS, lw=1.2))
    if teks:
        ax.text(x, y, teks, ha="center", va="center", fontsize=ukuran,
                fontweight="bold" if tebal else "normal", linespacing=1.3)


def panah(ax, titik, label=None, label_pos=0, label_dx=0.08, label_dy=0.1):
    """Garis patah melalui titik-titik; ujung terakhir diberi kepala panah."""
    for (x1, y1), (x2, y2) in zip(titik[:-2], titik[1:-1]):
        ax.plot([x1, x2], [y1, y2], color=GARIS, lw=1.2, solid_capstyle="butt")
    ax.annotate("", xy=titik[-1], xytext=titik[-2],
                arrowprops=dict(arrowstyle="-|>", color=GARIS, lw=1.2,
                                shrinkA=0, shrinkB=0, mutation_scale=14))
    if label:
        x, y = titik[label_pos]
        ax.text(x + label_dx, y + label_dy, label, fontsize=8, fontstyle="italic",
                ha="left", va="bottom")


def garis(ax, titik, putus=False):
    xs, ys = zip(*titik)
    ax.plot(xs, ys, color=GARIS, lw=1.2, ls="--" if putus else "-")


def simpan(fig, nama):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / nama
    fig.savefig(path, dpi=200, bbox_inches="tight", pad_inches=0.1, facecolor="white")
    plt.close(fig)
    print(f"Tersimpan: {path.relative_to(ROOT)}")


# ---------------------------------------------------------------- diagram umum

def alur_proses_bisnis():
    fig, ax = kanvas(12, 6, (0, 12), (0, 6))
    blok = [
        (2, "evaluasi", "EDM05.01\nEVALUASI",
         "PS-01 Identifikasi kebutuhan\npelaporan (Januari)\n\nPS-02 Strategi komunikasi\n(Februari)"),
        (6, "arahkan", "EDM05.02\nARAHKAN",
         "PS-03 Validasi dan persetujuan\nlaporan (bulanan)\n\nPS-04 Eskalasi gangguan\n(setiap kejadian)"),
        (10, "pantau", "EDM05.03\nPANTAU",
         "PS-05 Audit internal\n(Januari dan Juli)\n\nPS-06 Survei kepuasan\n(November–Desember)"),
    ]
    for x, warna, judul, isi in blok:
        kotak(ax, x, 3.9, 3.3, 2.6, warna=warna)
        ax.text(x, 4.75, judul, ha="center", va="center", fontsize=11, fontweight="bold")
        ax.text(x, 3.45, isi, ha="center", va="center", fontsize=9, linespacing=1.25)
    panah(ax, [(3.65, 3.9), (4.35, 3.9)])
    panah(ax, [(7.65, 3.9), (8.35, 3.9)])

    kotak(ax, 10, 1.2, 3.3, 0.9, "Tinjauan Manajemen\nISO 9001:2015", warna="netral", ukuran=10, tebal=True)
    panah(ax, [(10, 2.6), (10, 1.65)])
    panah(ax, [(8.35, 1.2), (2, 1.2), (2, 2.6)])
    ax.text(5.2, 1.3, "Hasil menjadi masukan periode berikutnya", ha="center", va="bottom",
            fontsize=9, fontstyle="italic")
    simpan(fig, "alur-proses-bisnis.png")


def struktur_organisasi():
    """Kasubbag TU satu tingkat di bawah Kepala Stasiun tetapi tidak membawahi ketua tim.
    Manajer Mutu dan Tim Auditor Internal adalah fungsi ISO (garis putus-putus)."""
    fig, ax = kanvas(12, 6, (0, 12.4), (-0.2, 6.2))
    x_ks = 4.65
    kotak(ax, x_ks, 5.5, 2.6, 0.75, "Kepala Stasiun", warna="evaluasi", ukuran=11, tebal=True)

    kotak(ax, 8.4, 5.5, 2.1, 0.75, "Manajer Mutu", warna="pantau", ukuran=9)
    kotak(ax, 11.1, 5.5, 2.1, 0.75, "Tim Auditor\nInternal", warna="pantau", ukuran=9)
    garis(ax, [(x_ks + 1.3, 5.5), (8.4 - 1.05, 5.5)], putus=True)
    garis(ax, [(8.4 + 1.05, 5.5), (11.1 - 1.05, 5.5)], putus=True)

    # Kasubbag TU sebagai cabang samping dari garis Kepala Stasiun
    garis(ax, [(x_ks, 5.12), (x_ks, 3.05)])
    garis(ax, [(x_ks, 4.25), (6.05, 4.25)])
    kotak(ax, 7.25, 4.25, 2.4, 0.85, "Kepala Subbagian\nTata Usaha", warna="evaluasi", ukuran=9)

    ketua = [(1.55, "Ketua Tim\nObservasi"), (x_ks, "Ketua Tim\nUdara Atas"),
             (7.75, "Ketua Tim\nForecaster"), (10.85, "Ketua Tim\nTeknisi")]
    garis(ax, [(1.55, 3.05), (10.85, 3.05)])
    for x, teks in ketua:
        garis(ax, [(x, 3.05), (x, 2.75)])
        kotak(ax, x, 2.3, 2.3, 0.9, teks, warna="arahkan", ukuran=9)
    for x, teks in [(1.55, "Observer"), (10.85, "Teknisi")]:
        garis(ax, [(x, 1.85), (x, 1.35)])
        kotak(ax, x, 0.9, 2.3, 0.9, teks, warna="netral", ukuran=9)

    ax.text(12.3, -0.15, "- - - -  fungsi sistem manajemen mutu ISO 9001:2015", ha="right", va="bottom",
            fontsize=8, fontstyle="italic")
    simpan(fig, "struktur-organisasi.png")


def alur_data():
    fig, ax = kanvas(12, 4, (0, 12), (0.2, 3.6))
    kotak(ax, 1.1, 2.8, 1.8, 0.8, "AWOS", warna="evaluasi", ukuran=10, tebal=True)
    kotak(ax, 4.5, 2.8, 2.9, 1.15, "Server Lokal Olah Data\n(sistem integrasi\nAWOS–MetSoft V2)",
          warna="arahkan", ukuran=9)
    kotak(ax, 8.0, 2.8, 2.0, 0.8, "MetSoft V2", warna="arahkan", ukuran=10, tebal=True)
    kotak(ax, 10.9, 2.8, 1.9, 0.9, "BMNas Pusat /\nPengguna", warna="netral", ukuran=9)
    kotak(ax, 8.0, 0.95, 2.0, 0.8, "Webserver", warna="pantau", ukuran=10, tebal=True)
    kotak(ax, 10.9, 0.95, 1.9, 0.9, "Publik\n(METAR/TAF/SPECI)", warna="netral", ukuran=9)
    panah(ax, [(2.0, 2.8), (3.05, 2.8)])
    panah(ax, [(5.95, 2.8), (7.0, 2.8)])
    panah(ax, [(9.0, 2.8), (9.95, 2.8)])
    panah(ax, [(4.5, 2.22), (4.5, 0.95), (7.0, 0.95)])
    panah(ax, [(9.0, 0.95), (9.95, 0.95)])
    simpan(fig, "alur-data.png")


# ---------------------------------------------------------------- flowchart prosedur

CM = 1 / 2.54           # satu satuan gambar = 1 cm pada ukuran cetak
HEADER_H = 1.0          # tinggi baris judul lajur
TINGGI_MAKS = 13.0      # tinggi maksimum gambar (cm) agar muat di halaman landscape
UKURAN_TEKS = 7.5


def flowchart(nama, lajur, simpul, sambungan, kembali, lebar_cm=24.0):
    """Flowchart lajur vertikal (swimlane): satu kolom per jabatan, alur dari atas ke bawah.

    Gambar dibuat pada ukuran cetak sebenarnya agar ukuran huruf sesuai di dokumen.

    lajur     : daftar label jabatan, dari kiri ke kanan
    simpul    : {id: (indeks_lajur, baris, teks, jenis)} jenis = mulai|selesai|proses|keputusan
    sambungan : [(dari, ke, label)] alur maju (ke baris di bawahnya)
    kembali   : [(dari, ke, label, jarak, dy)] alur balik ke langkah sebelumnya, masuk dari sisi
                kanan simpul tujuan; jarak = jarak jalur dari sisi kanan, dy = geser titik masuk
    """
    n_lajur = len(lajur)
    n_baris = max(b for _, b, _, _ in simpul.values()) + 1
    lebar_lajur = lebar_cm / n_lajur
    jarak_baris = max(1.0, min(1.15, (TINGGI_MAKS - HEADER_H - 0.5) / n_baris))
    tinggi = HEADER_H + 0.3 + n_baris * jarak_baris + 0.2
    fig = plt.figure(figsize=(lebar_cm * CM, tinggi * CM))
    ax = fig.add_axes([0, 0, 1, 1])  # area gambar memenuhi kanvas agar skala 1:1 dengan cm
    ax.set_xlim(0, lebar_cm)
    ax.set_ylim(0, tinggi)
    ax.set_aspect("equal")
    ax.axis("off")

    for i, label in enumerate(lajur):
        x0 = i * lebar_lajur
        ax.add_patch(Rectangle((x0, 0), lebar_lajur, tinggi - HEADER_H,
                               fc=WARNA["lajur"] if i % 2 == 0 else "white", ec=GARIS, lw=0.6))
        ax.add_patch(Rectangle((x0, tinggi - HEADER_H), lebar_lajur, HEADER_H,
                               fc=WARNA["evaluasi"], ec=GARIS, lw=0.6))
        ax.text(x0 + lebar_lajur / 2, tinggi - HEADER_H / 2, label, ha="center", va="center",
                fontsize=8, fontweight="bold", linespacing=1.2)

    box_w = min(lebar_lajur - 0.6, 4.8)
    box_h = 0.7 * jarak_baris
    dia_w, dia_h = min(lebar_lajur - 0.6, 3.8), 0.87 * jarak_baris
    oval_w, oval_h = 2.0, 0.48 * jarak_baris

    posisi = {}
    for sid, (li, baris, teks, jenis) in simpul.items():
        x = (li + 0.5) * lebar_lajur
        y = tinggi - HEADER_H - 0.3 - (baris + 0.5) * jarak_baris
        if jenis in ("mulai", "selesai"):
            w, h = oval_w, oval_h
            ax.add_patch(Ellipse((x, y), w, h, fc=WARNA["netral"], ec=GARIS, lw=0.9))
            ax.text(x, y, teks, ha="center", va="center", fontsize=UKURAN_TEKS, fontweight="bold")
        elif jenis == "keputusan":
            w, h = dia_w, dia_h
            ax.add_patch(Polygon([(x, y + h / 2), (x + w / 2, y), (x, y - h / 2), (x - w / 2, y)],
                                 closed=True, fc=WARNA["pantau"], ec=GARIS, lw=0.9))
            ax.text(x, y, teks, ha="center", va="center", fontsize=UKURAN_TEKS, linespacing=1.15)
        else:
            w, h = box_w, box_h
            ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc=WARNA["arahkan"], ec=GARIS, lw=0.9))
            ax.text(x, y, teks, ha="center", va="center", fontsize=UKURAN_TEKS, linespacing=1.15)
        posisi[sid] = (x, y, w, h, jenis)

    def garis_panah(titik):
        for (x1, y1), (x2, y2) in zip(titik[:-2], titik[1:-1]):
            ax.plot([x1, x2], [y1, y2], color=GARIS, lw=0.9)
        ax.annotate("", xy=titik[-1], xytext=titik[-2],
                    arrowprops=dict(arrowstyle="-|>", color=GARIS, lw=0.9,
                                    shrinkA=0, shrinkB=0, mutation_scale=8))

    def tulis_label(x, y, teks, ha="left", va="top"):
        ax.text(x, y, teks, fontsize=6.5, fontstyle="italic", ha=ha, va=va)

    # Sisi simpul yang sudah dipakai alur balik (kiri bila tujuan di kiri, selain itu kanan)
    sisi_terpakai = {(a, -1 if posisi[b][0] < posisi[a][0] - 1e-6 else 1) for a, b, *_ in kembali}

    for a, b, label in sambungan:
        xa, ya, wa, ha, jenis_a = posisi[a]
        xb, yb, wb, hb, _ = posisi[b]
        arah = 1 if xb > xa else -1
        if abs(xa - xb) < 1e-6:
            garis_panah([(xa, ya - ha / 2), (xb, yb + hb / 2)])
            if label:
                tulis_label(xa + 0.12, ya - ha / 2 - 0.03, label)
        elif jenis_a == "keputusan" and (a, arah) not in sisi_terpakai:
            # Dari sudut samping belah ketupat, mendatar ke lajur tujuan, lalu turun
            x0 = xa + arah * wa / 2
            garis_panah([(x0, ya), (xb, ya), (xb, yb + hb / 2)])
            if label:
                tulis_label(x0 + arah * 0.1, ya + 0.05, label, ha="left" if arah > 0 else "right",
                            va="bottom")
        else:
            ym = (ya - ha / 2 + yb + hb / 2) / 2
            garis_panah([(xa, ya - ha / 2), (xa, ym), (xb, ym), (xb, yb + hb / 2)])
            if label:
                tulis_label(xa + 0.12, ya - ha / 2 - 0.03, label)

    for a, b, label, jarak, dy in kembali:
        xa, ya, wa, ha, _ = posisi[a]
        xb, yb, wb, hb, _ = posisi[b]
        if xb < xa - 1e-6:
            # Tujuan di lajur kiri: keluar dari sisi kiri, masuk ke sisi kanan tujuan
            x0, x_tuju = xa - wa / 2, xb + wb / 2
            x_jalur = x_tuju + jarak
            ha_label = "right"
        else:
            # Tujuan di lajur yang sama atau kanan: keluar dari sisi kanan, masuk ke sisi kiri/kanan
            x0 = xa + wa / 2
            if xb > xa + 1e-6:
                x_tuju = xb - wb / 2
                x_jalur = x_tuju - jarak
            else:
                x_tuju = xb + wb / 2
                x_jalur = x_tuju + jarak
            ha_label = "left"
        garis_panah([(x0, ya), (x_jalur, ya), (x_jalur, yb + dy), (x_tuju, yb + dy)])
        if label:
            dx = -0.1 if ha_label == "right" else 0.1
            tulis_label(x0 + dx, ya + 0.05, label, ha=ha_label, va="bottom")

    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / nama
    fig.savefig(path, dpi=250, facecolor="white")
    plt.close(fig)
    print(f"Tersimpan: {path.relative_to(ROOT)}")


def flowchart_ps03():
    lajur = ["Teknisi", "Ketua Tim Teknisi\n(bersama KTO/KTUA)", "Kepala Subbagian\nTata Usaha", "Kepala Stasiun\n(atau Plh)"]
    simpul = {
        "mulai": (0, 0, "Mulai", "mulai"),
        1: (0, 1, "1. Ambil data dari catatan resmi\n(MetSoft V2, log AWOS, logbook)", "proses"),
        2: (0, 2, "2. Susun draf laporan", "proses"),
        3: (0, 3, "3. Periksa sendiri\n(FM-03 bagian A)", "proses"),
        4: (1, 4, "4. Hitung ulang:\nsesuai?", "keputusan"),
        5: (2, 5, "5. Periksa kelengkapan\nadministrasi", "proses"),
        6: (3, 6, "6. Disetujui?", "keputusan"),
        7: (2, 7, "7. Kirim laporan melalui\nsaluran resmi", "proses"),
        8: (2, 8, "8. Arsipkan bukti penerimaan", "proses"),
        "selesai": (2, 9, "Selesai", "selesai"),
    }
    sambungan = [
        ("mulai", 1, None), (1, 2, None), (2, 3, None), (3, 4, None),
        (4, 5, "Ya"), (5, 6, None), (6, 7, "Ya"), (7, 8, None), (8, "selesai", None),
    ]
    kembali = [
        (4, 2, "Tidak", 0.4, 0.15),
        (6, 2, "Tidak", 0.8, -0.15),
    ]
    flowchart("flowchart-ps-edm05-03.png", lajur, simpul, sambungan, kembali)


def flowchart_ps01():
    lajur = ["Kepala Stasiun", "Kepala Subbagian\nTata Usaha", "Manajer Mutu",
             "Ketua Tim Observasi /\nUdara Atas / Forecaster", "Ketua Tim Teknisi"]
    simpul = {
        "mulai": (0, 0, "Mulai", "mulai"),
        1: (0, 1, "1. Perintahkan peninjauan\n(awal tahun / ada pemicu)", "proses"),
        2: (1, 2, "2. Kumpulkan peraturan,\ninstruksi BMNas Pusat, LOCA", "proses"),
        3: (4, 3, "3. Identifikasi dan\nkelompokkan stakeholder", "proses"),
        4: (4, 4, "4. Identifikasi laporan\nwajib terkait TI", "proses"),
        5: (3, 5, "5. Identifikasi kebutuhan\ninformasi pengguna", "proses"),
        6: (4, 6, "6. Susun draf FM-EDM05-01", "proses"),
        7: (2, 7, "7. Sesuai aturan,\nLOCA, dan ISO?", "keputusan"),
        8: (0, 8, "8. Sahkan daftar\nkebutuhan pelaporan", "proses"),
        9: (1, 9, "9. Distribusikan dan\narsipkan", "proses"),
        "selesai": (1, 10, "Selesai", "selesai"),
    }
    sambungan = [("mulai", 1, None), (1, 2, None), (2, 3, None), (3, 4, None), (4, 5, None),
                 (5, 6, None), (6, 7, None), (7, 8, "Ya"), (8, 9, None), (9, "selesai", None)]
    kembali = [(7, 6, "Tidak", 0.25, 0.0)]
    flowchart("flowchart-ps-edm05-01.png", lajur, simpul, sambungan, kembali)


def flowchart_ps02():
    lajur = ["Kepala Stasiun", "Kepala Subbagian\nTata Usaha", "Manajer Mutu", "Ketua Tim Teknisi",
             "Ketua Tim Observasi"]
    simpul = {
        "mulai": (0, 0, "Mulai", "mulai"),
        1: (0, 1, "1. Beri arahan (awal tahun\natau saat LOCA direvisi)", "proses"),
        2: (3, 2, "2. Petakan stakeholder\n(FM-EDM05-01, LOCA)", "proses"),
        34: (3, 3, "3–4. Tetapkan format, saluran,\nPJ, dan bukti (bersama KTF)", "proses"),
        5: (3, 4, "5. Susun draf FM-EDM05-02", "proses"),
        6: (1, 5, "6. Rapat pembahasan draf\n(MM dan seluruh Ketua Tim)", "proses"),
        7: (2, 6, "7. Hasil perbaikan\nsesuai?", "keputusan"),
        8: (0, 7, "8. Sahkan Matriks\nKomunikasi", "proses"),
        9: (1, 8, "9. Sosialisasikan ke pegawai\ndan pihak dalam LOCA", "proses"),
        10: (4, 9, "10. Mutakhirkan kontak\ndi meja dinas jaga", "proses"),
        "selesai": (4, 10, "Selesai", "selesai"),
    }
    sambungan = [("mulai", 1, None), (1, 2, None), (2, 34, None), (34, 5, None), (5, 6, None),
                 (6, 7, None), (7, 8, "Ya"), (8, 9, None), (9, 10, None), (10, "selesai", None)]
    kembali = [(7, 5, "Tidak", 0.25, 0.0)]
    flowchart("flowchart-ps-edm05-02.png", lajur, simpul, sambungan, kembali)


def flowchart_ps04():
    lajur = ["Observer (dinas jaga)", "Teknisi", "Ketua Tim Teknisi", "Kepala Stasiun",
             "Kepala Subbagian\nTata Usaha"]
    simpul = {
        "mulai": (0, 0, "Mulai", "mulai"),
        12: (0, 1, "1–2. Deteksi gangguan, catat\nwaktu, tentukan tingkat", "proses"),
        3: (0, 2, "3. Lapor berjenjang sesuai\ntingkat (KE-EDM05-01 butir 8)", "proses"),
        "d": (0, 3, "Sedang/berat?", "keputusan"),
        4: (0, 4, "4. Jalankan jalur cadangan\n(website, medsos, LOCA)", "proses"),
        56: (1, 5, "5–6. Tangani, kabari tiap\n30 menit, pastikan pulih", "proses"),
        7: (1, 6, "7. Isi FM-EDM05-04 semua\ngangguan (≤ 1×24 jam)", "proses"),
        8: (2, 7, "8. Lengkap?", "keputusan"),
        9: (3, 8, "9. Setujui dan tetapkan\ntindakan korektif", "proses"),
        10: (2, 9, "10. Cocokkan logbook dengan\nFM-EDM05-04 (bulanan)", "proses"),
        11: (4, 10, "11. Arsipkan dan\nrekap bulanan", "proses"),
        "selesai": (4, 11, "Selesai", "selesai"),
    }
    sambungan = [("mulai", 12, None), (12, 3, None), (3, "d", None), ("d", 4, "Ya"),
                 ("d", 56, "Tidak"), (4, 56, None), (56, 7, None), (7, 8, None),
                 (8, 9, "Ya"), (9, 10, None), (10, 11, None), (11, "selesai", None)]
    kembali = [(8, 7, "Tidak", 0.25, 0.0)]
    flowchart("flowchart-ps-edm05-04.png", lajur, simpul, sambungan, kembali)


def flowchart_ps05():
    lajur = ["Kepala Stasiun", "Manajer Mutu", "Tim Auditor Internal", "Ketua Tim terkait", "Teknisi"]
    simpul = {
        "mulai": (1, 0, "Mulai", "mulai"),
        1: (1, 1, "1. Susun program audit (Juni,\nDesember), tunjuk auditor", "proses"),
        2: (0, 2, "2. Setujui program,\nterbitkan surat tugas", "proses"),
        3: (4, 3, "3. Siapkan data audit\n(MetSoft V2, FM-03, FM-04)", "proses"),
        45: (2, 4, "4–5. Nilai pelaporan dan\nkomunikasi (FM-05 bag. A, B)", "proses"),
        6: (2, 5, "6. Tetapkan temuan dan\nketidaksesuaian", "proses"),
        7: (2, 6, "7. Rapat penutupan audit\n(bersama Ketua Tim terkait)", "proses"),
        8: (3, 7, "8. Susun usulan tindakan\nkorektif (FM-05 bag. C)", "proses"),
        9: (1, 8, "9. Sajikan di tinjauan\nmanajemen", "proses"),
        10: (0, 9, "10. Tetapkan tindakan\nkorektif, PJ, batas waktu", "proses"),
        11: (1, 10, "11. Pantau dan verifikasi\ntindakan korektif", "proses"),
        "selesai": (1, 11, "Selesai", "selesai"),
    }
    sambungan = [("mulai", 1, None), (1, 2, None), (2, 3, None), (3, 45, None), (45, 6, None),
                 (6, 7, None), (7, 8, None), (8, 9, None), (9, 10, None), (10, 11, None),
                 (11, "selesai", None)]
    flowchart("flowchart-ps-edm05-05.png", lajur, simpul, sambungan, [])


def flowchart_ps06():
    lajur = ["Kepala Stasiun", "Kepala Subbagian\nTata Usaha", "Manajer Mutu", "Ketua Tim Forecaster"]
    simpul = {
        "mulai": (0, 0, "Mulai", "mulai"),
        1: (0, 1, "1. Perintahkan survei\nkepuasan stakeholder", "proses"),
        2: (3, 2, "2. Susun / perbarui\nkuesioner FM-EDM05-06", "proses"),
        3: (2, 3, "3. Kuesioner\nsesuai?", "keputusan"),
        4: (0, 4, "4. Setujui kuesioner dan\nsurat pengantar", "proses"),
        5: (1, 5, "5. Kirim kuesioner\n(saluran FM-EDM05-02)", "proses"),
        67: (3, 6, "6–7. Kumpulkan jawaban\n(14 hari) dan olah hasil", "proses"),
        8: (3, 7, "8. Susun laporan hasil\nsurvei dan usulan", "proses"),
        9: (2, 8, "9. Laporan\nsesuai?", "keputusan"),
        10: (0, 9, "10. Setujui dan tetapkan\ntindak lanjut", "proses"),
        11: (1, 10, "11. Sampaikan ringkasan\nhasil ke stakeholder", "proses"),
        "selesai": (1, 11, "Selesai", "selesai"),
    }
    sambungan = [("mulai", 1, None), (1, 2, None), (2, 3, None), (3, 4, "Ya"), (4, 5, None),
                 (5, 67, None), (67, 8, None), (8, 9, None), (9, 10, "Ya"), (10, 11, None),
                 (11, "selesai", None)]
    kembali = [(3, 2, "Tidak", 0.25, 0.0), (9, 8, "Tidak", 0.25, 0.0)]
    flowchart("flowchart-ps-edm05-06.png", lajur, simpul, sambungan, kembali)


# ---------------------------------------------------------------- logo

def logo_bmnas():
    """Logo fiktif Badan Meteorologi Nasional: awan di atas garis angin dalam lingkaran."""
    import numpy as np
    from matplotlib.patches import Circle

    biru = "#1F4E79"
    fig = plt.figure(figsize=(3, 3.6))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(-1.25, 1.25)
    ax.set_ylim(-1.6, 1.4)
    ax.set_aspect("equal")
    ax.axis("off")

    lingkaran = Circle((0, 0.2), 1.0, fc=biru, ec=biru, lw=3)
    ax.add_patch(lingkaran)
    ax.add_patch(Circle((0, 0.2), 0.9, fc="none", ec="white", lw=2.5))

    # Awan: gabungan lingkaran dan persegi berwarna putih
    for x, y, r in [(-0.34, 0.52, 0.22), (-0.04, 0.66, 0.31), (0.3, 0.53, 0.23)]:
        ax.add_patch(Circle((x, y), r, fc="white", ec="none"))
    ax.add_patch(FancyBboxPatch((-0.62, 0.3), 1.2, 0.24, boxstyle="round,pad=0,rounding_size=0.12",
                                fc="white", ec="none"))

    # Garis angin bergelombang, dipotong mengikuti cincin dalam
    batas = Circle((0, 0.2), 0.9, transform=ax.transData)
    x = np.linspace(-0.9, 0.9, 200)
    for y0, fase in [(0.02, 0.0), (-0.22, 0.8), (-0.46, 1.6)]:
        (garis_angin,) = ax.plot(x, y0 + 0.06 * np.sin(5 * x + fase), color="white", lw=4,
                                 solid_capstyle="round")
        garis_angin.set_clip_path(batas)

    ax.text(0, -1.22, "BMNas", ha="center", va="center", fontsize=30, fontweight="bold", color=biru)

    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "logo-bmnas.png"
    fig.savefig(path, dpi=300, transparent=True)
    plt.close(fig)
    print(f"Tersimpan: {path.relative_to(ROOT)}")


if __name__ == "__main__":
    logo_bmnas()
    alur_proses_bisnis()
    struktur_organisasi()
    alur_data()
    flowchart_ps01()
    flowchart_ps02()
    flowchart_ps03()
    flowchart_ps04()
    flowchart_ps05()
    flowchart_ps06()
