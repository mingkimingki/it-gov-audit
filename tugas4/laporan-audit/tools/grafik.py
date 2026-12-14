"""Grafik capaian tingkat kapabilitas EDM05 untuk laporan hasil audit.

Angka diambil dari tabel penilaian aktivitas di draf/03-hasil-audit.md
(N = 0, P = 1, L = 2, F = 3; capaian = jumlah nilai / (3 x jumlah aktivitas)).

Jalankan dari folder tugas4/laporan-audit:
    ../../.venv/bin/python tools/grafik.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "draf" / "gambar" / "capaian-kapabilitas.png"

NILAI = {"N": 0, "P": 1, "L": 2, "F": 3}
RATING = {
    "Level 2": ["F", "L", "L", "F", "L", "L"],  # 1.1, 1.2, 1.3, 2.1, 2.2, 2.3
    "Level 3": ["P", "L"],                      # 1.4, 2.4
    "Level 4": ["P", "P", "N"],                 # 3.1, 3.2, 3.3
}

SERI = "#257de0"        # slot kategorikal 1 (satu seri, tanpa legenda)
TEKS = "#191919"
TEKS_2 = "#666666"
GARIS = "#d9d9d9"


def kategori(persen):
    if persen <= 15:
        return "N"
    if persen <= 50:
        return "P"
    if persen <= 85:
        return "L"
    return "F"


def main():
    label = list(RATING)
    capaian = [100 * sum(NILAI[r] for r in rs) / (3 * len(rs)) for rs in RATING.values()]

    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(7.5, 4.2), dpi=200)
    fig.patch.set_facecolor("white")

    # Batas skala N/P/L/F sebagai garis bantu yang samar
    for batas in (15, 50, 85):
        ax.axhline(batas, color=GARIS, linewidth=1, zorder=0)
    for y, teks in ((7.5, "N"), (32.5, "P"), (67.5, "L"), (92.5, "F")):
        ax.text(2.62, y, teks, va="center", ha="left", fontsize=9, color=TEKS_2)

    bars = ax.bar(label, capaian, width=0.5, color=SERI, zorder=2)
    for bar, nilai in zip(bars, capaian):
        ax.text(bar.get_x() + bar.get_width() / 2, nilai + 2, f"{nilai:.1f}% ({kategori(nilai)})".replace(".", ","),
                ha="center", va="bottom", fontsize=10, color=TEKS)

    ax.set_ylim(0, 105)
    ax.set_xlim(-0.6, 2.75)
    ax.set_ylabel("Capaian aktivitas (%)", color=TEKS_2, fontsize=9)
    ax.tick_params(colors=TEKS_2, labelsize=9)
    ax.tick_params(axis="x", colors=TEKS, labelsize=10)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GARIS)
    ax.set_title("Capaian aktivitas EDM05 per tingkat kapabilitas (target: Level 3)",
                 fontsize=11, color=TEKS, loc="left")
    fig.text(0.01, 0.01, "Status: Level 2 tercapai (L); Level 3 belum tercapai (P); Level 4 belum tercapai (P). "
             "Garis bantu: batas skala N/P/L/F (15%, 50%, 85%).", fontsize=7.5, color=TEKS_2)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, facecolor="white")
    print(f"Tersimpan: {OUT}")


if __name__ == "__main__":
    main()
