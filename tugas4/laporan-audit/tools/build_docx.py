"""Gabungkan draf Markdown laporan hasil audit EDM05 menjadi satu dokumen Word (.docx),
lalu ekspor ke PDF melalui LibreOffice (daftar isi diperbarui saat ekspor).

Jalankan dari folder tugas4/laporan-audit:
    ../../.venv/bin/python tools/grafik.py       # bila angka penilaian berubah
    ../../.venv/bin/python tools/build_docx.py
"""

import re
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from markdown_it import MarkdownIt
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DRAF = ROOT / "draf"
HASIL = ROOT / "hasil"
NAMA_BERKAS = "Laporan Hasil Audit EDM05 - Stasiun Meteorologi Nusantara Jaya"
OUTPUT = HASIL / f"{NAMA_BERKAS}.docx"
LOGO = ROOT.parent.parent / "tugas2" / "draf" / "gambar" / "logo-bmnas.png"
EKSPOR_PDF = Path(__file__).resolve().parent / "ekspor_pdf.py"

JUDUL_HEADER = "Laporan Hasil Audit EDM05 – Stasiun Meteorologi Kelas II Bandara Nusantara Jaya"
FONT = "Times New Roman"
TAHUN_SAMPUL = "2027"
ANGGOTA = [
    "YOHANNES (25.55.2910)",
    "EKA PUTRA KURNIA (25.55.2927)",
    "ERLISNAWATI (25.55.2882)",
    "SRI REJEKI (25.55.2906)",
]

# (berkas, orientasi landscape?)
BAGIAN = [
    ("00-ringkasan-eksekutif.md", False),
    ("01-pendahuluan.md", False),
    ("02-pelaksanaan-audit.md", False),
    ("03-hasil-audit.md", True),
    ("04-temuan-audit.md", False),
    ("05-rekomendasi.md", True),
    ("06-penutup.md", False),
    ("07-lampiran.md", True),
]

KODE_DI_TEKS = re.compile(r"((?:PE|PA|KE|PS|FM)-EDM05(?:-\d+)?)")
A4_PENDEK, A4_PANJANG = Cm(21.0), Cm(29.7)
MARGIN = Cm(2.54)
WARNA_JUDUL_TABEL = "D9E2F3"
LEBAR_LABEL = Cm(3.6)  # kolom pertama tabel dua kolom (Unsur/Item/Aspek)


# ---------------------------------------------------------------- utilitas XML

def set_cell_shading(cell, hex_color):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    cell._tc.get_or_add_tcPr().append(shd)


def set_repeat_header(row):
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    row._tr.get_or_add_trPr().append(el)


def set_cant_split(row):
    el = OxmlElement("w:cantSplit")
    el.set(qn("w:val"), "true")
    row._tr.get_or_add_trPr().append(el)


def set_fixed_layout(table):
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    table._tbl.tblPr.append(layout)


def set_widths(table, widths):
    for col, w in zip(table.columns, widths):
        col.width = w
    for row in table.rows:
        for cell, w in zip(row.cells, widths):
            cell.width = w


def add_field(paragraph, instr, size=None, placeholder="1"):
    """Sisipkan field Word (PAGE, TOC, dll.)."""
    def run_with(el):
        run = paragraph.add_run()
        if size:
            run.font.size = size
        run._r.append(el)

    for jenis in ("begin", None, "separate"):
        if jenis is None:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = instr
        else:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), jenis)
        run_with(el)
    r = paragraph.add_run(placeholder)
    if size:
        r.font.size = size
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run_with(end)


def add_text(paragraph, text):
    """Tambahkan teks; tanda hubung di dalam kode dokumen (mis. FM-EDM05-01) tidak dipotong."""
    runs = []
    for part in KODE_DI_TEKS.split(text):
        if not part:
            continue
        run = paragraph.add_run()
        if KODE_DI_TEKS.fullmatch(part):
            for k, piece in enumerate(part.split("-")):
                if k:
                    run._r.append(OxmlElement("w:noBreakHyphen"))
                t = OxmlElement("w:t")
                t.text = piece
                run._r.append(t)
        else:
            run.text = part
        runs.append(run)
    return runs


def compact(paragraph):
    fmt = paragraph.paragraph_format
    fmt.space_before = Pt(0)
    fmt.space_after = Pt(0)
    fmt.line_spacing = 1.0


def teks_inline(inline):
    return "".join(c.content for c in (inline.children or []) if c.type in ("text", "code_inline"))


# ---------------------------------------------------------------- pembangun

class Builder:
    def __init__(self):
        self.doc = Document()
        self.md = MarkdownIt("commonmark").enable("table")
        self.landscape = False
        self._setup_styles()
        self._apply_page(self.doc.sections[0], False)

    # ---------- gaya dan halaman

    def _setup_styles(self):
        styles = self.doc.styles
        normal = styles["Normal"]
        normal.font.name = FONT
        normal.font.size = Pt(12)
        normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        normal.paragraph_format.space_after = Pt(6)
        normal.paragraph_format.line_spacing = 1.15

        for level, size in {1: 16, 2: 13, 3: 12}.items():
            style = styles[f"Heading {level}"]
            style.font.name = FONT
            style.font.size = Pt(size)
            style.font.bold = True
            style.font.italic = False
            style.font.color.rgb = RGBColor(0, 0, 0)
            r_fonts = style.element.rPr.find(qn("w:rFonts"))
            if r_fonts is None:
                r_fonts = OxmlElement("w:rFonts")
                style.element.rPr.append(r_fonts)
            for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
                r_fonts.set(qn(attr), FONT)
            for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
                r_fonts.attrib.pop(qn(attr), None)
            style.paragraph_format.space_before = Pt(12)
            style.paragraph_format.space_after = Pt(6)
            style.paragraph_format.keep_with_next = True
        styles["Heading 1"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

        # Word menawarkan pembaruan daftar isi saat dokumen dibuka
        update = OxmlElement("w:updateFields")
        update.set(qn("w:val"), "true")
        self.doc.settings.element.append(update)

    def _apply_page(self, section, landscape):
        if landscape:
            section.orientation = WD_ORIENT.LANDSCAPE
            section.page_width, section.page_height = A4_PANJANG, A4_PENDEK
        else:
            section.orientation = WD_ORIENT.PORTRAIT
            section.page_width, section.page_height = A4_PENDEK, A4_PANJANG
        for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
            setattr(section, side, MARGIN)
        section.header_distance = Cm(1.0)

    @property
    def text_width(self):
        section = self.doc.sections[-1]
        return section.page_width - section.left_margin - section.right_margin

    def new_section(self, landscape=False):
        section = self.doc.add_section(WD_SECTION.NEW_PAGE)
        self._apply_page(section, landscape)
        self.landscape = landscape
        header = section.header
        header.is_linked_to_previous = False
        p = header.paragraphs[0]
        p.text = ""
        run = p.add_run(JUDUL_HEADER + "  |  Halaman ")
        run.font.size = Pt(9)
        add_field(p, "PAGE", size=Pt(9))
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT

    # ---------- halaman khusus

    def _baris_tengah(self, text, size=12, bold=False, space_after=0):
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        compact(p)
        p.paragraph_format.space_after = Pt(space_after)
        r = p.add_run(text)
        r.font.size = Pt(size)
        r.bold = bold
        return p

    def sampul(self):
        self._baris_tengah("", space_after=24)
        self._baris_tengah("LAPORAN HASIL AUDIT", 22, True, 4)
        self._baris_tengah("TEKNOLOGI INFORMASI", 22, True, 24)
        self._baris_tengah("Audit Tata Kelola TI Proses EDM05", 14, True, 2)
        p = self._baris_tengah("", 14, True, 2)
        r = p.add_run("Ensured Stakeholder Engagement")
        r.italic, r.bold, r.font.size = True, True, Pt(14)
        r = p.add_run(" (COBIT 2019)")
        r.bold, r.font.size = True, Pt(14)
        self._baris_tengah("pada Stasiun Meteorologi Kelas II Bandara Nusantara Jaya", 14, True, 8)
        self._baris_tengah("Periode yang diaudit: 1 Januari – 31 Desember 2026", 12, False, 30)
        p = self._baris_tengah("", space_after=30)
        p.runs[0].add_picture(str(LOGO), height=Cm(4))
        self._baris_tengah("DAFTAR ANGGOTA KELOMPOK", 12, True, 4)
        for nama in ANGGOTA:
            self._baris_tengah(nama, 12)
        self._baris_tengah("", space_after=40)
        self._baris_tengah("PROGRAM STUDI S2 PJJ INFORMATIKA", 12, True)
        self._baris_tengah("UNIVERSITAS AMIKOM YOGYAKARTA", 12, True)
        self._baris_tengah(TAHUN_SAMPUL, 12, True)

    def daftar_isi(self):
        self.new_section()
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run("DAFTAR ISI")
        r.bold = True
        r.font.size = Pt(16)
        add_field(self.doc.add_paragraph(), 'TOC \\o "1-2" \\h \\z \\u',
                  placeholder="Klik kanan lalu pilih Update Field untuk menampilkan daftar isi.")

    # ---------- render markdown

    def render_file(self, relpath, landscape, section_baru=True):
        tokens = self.md.parse((DRAF / relpath).read_text(encoding="utf-8"))
        base_dir = (DRAF / relpath).parent
        if section_baru:
            self.new_section(landscape=landscape)
        i = 0
        list_stack = []
        quote = False
        while i < len(tokens):
            tok = tokens[i]
            t = tok.type
            if t == "heading_open":
                level = int(tok.tag[1])
                h = self.doc.add_heading(level=min(level, 3))
                self._inline(h, tokens[i + 1])
                i += 3
                continue
            if t in ("bullet_list_open", "ordered_list_open"):
                start = int(tok.attrGet("start") or 1)
                list_stack.append({"ordered": t == "ordered_list_open", "n": start - 1})
            elif t in ("bullet_list_close", "ordered_list_close"):
                list_stack.pop()
            elif t == "list_item_open":
                list_stack[-1]["n"] += 1
            elif t == "blockquote_open":
                quote = True
            elif t == "blockquote_close":
                quote = False
            elif t == "paragraph_open":
                inline = tokens[i + 1]
                images = [c for c in (inline.children or []) if c.type == "image"]
                if images:
                    for img in images:
                        self._gambar(base_dir / img.attrGet("src"), img.content)
                    i += 3
                    continue
                p = self.doc.add_paragraph()
                if list_stack:
                    info = list_stack[-1]
                    depth = len(list_stack)
                    fmt = p.paragraph_format
                    fmt.left_indent = Cm(0.75 * depth)
                    fmt.first_line_indent = Cm(-0.6)
                    fmt.space_after = Pt(3)
                    fmt.tab_stops.add_tab_stop(Cm(0.75 * depth))
                    p.add_run(f"{info['n']}.\t" if info["ordered"] else "•\t")
                else:
                    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                if quote:
                    p.paragraph_format.left_indent = Cm(0.75)
                    p.paragraph_format.right_indent = Cm(0.75)
                self._inline(p, inline, italic=quote, size=Pt(10) if quote else None)
                i += 3
                continue
            elif t == "table_open":
                j = i
                while tokens[j].type != "table_close":
                    j += 1
                self._table(tokens[i:j + 1])
                i = j + 1
                continue
            i += 1

    def _gambar(self, path, keterangan):
        with Image.open(path) as im:
            w_px, h_px = im.size
        section = self.doc.sections[-1]
        max_h = section.page_height - section.top_margin - section.bottom_margin - Cm(3)
        width = min(self.text_width, int(max_h * w_px / h_px), Cm(19))
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_with_next = True
        p.add_run().add_picture(str(path), width=width)
        cap = self.doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = cap.add_run(f"Gambar: {keterangan}")
        r.italic = True
        r.font.size = Pt(10)

    def _inline(self, paragraph, inline, italic=False, bold=False, size=None):
        b, it = bold, italic
        for child in inline.children or []:
            ct = child.type
            if ct == "strong_open":
                b = True
            elif ct == "strong_close":
                b = bold
            elif ct == "em_open":
                it = True
            elif ct == "em_close":
                it = italic
            elif ct in ("softbreak", "hardbreak"):
                paragraph.add_run().add_break(WD_BREAK.LINE)
            elif ct in ("text", "code_inline"):
                for r in add_text(paragraph, child.content):
                    r.bold = b or None
                    r.italic = it or None
                    if size:
                        r.font.size = size

    def _table(self, toks):
        rows, current = [], None
        for k, tok in enumerate(toks):
            if tok.type == "tr_open":
                current = []
            elif tok.type in ("th_open", "td_open"):
                current.append(toks[k + 1])
            elif tok.type == "tr_close":
                rows.append(current)
        ncols = max(len(r) for r in rows)
        table = self.doc.add_table(rows=len(rows), cols=ncols)
        table.style = "Table Grid"
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_fixed_layout(table)

        size = Pt(9) if ncols >= 6 else Pt(10)
        width = self.text_width
        dua_kolom = ncols == 2
        tanda_tangan = ncols == 4 and teks_inline(rows[0][0]) == ""  # tabel tanda tangan pengesahan
        if dua_kolom:
            widths = [LEBAR_LABEL, width - LEBAR_LABEL]
        elif tanda_tangan:
            widths = [Cm(3.2)] + [int((width - Cm(3.2)) / 3)] * 3
        else:
            widths = self._auto_widths(rows, ncols, width, size)
        set_widths(table, widths)

        # Kolom berisi nilai pendek (rating, Ya/Tidak, kode temuan) dibuat rata tengah
        tengah = []
        for ci in range(ncols):
            isi = [teks_inline(r[ci]) for r in rows[1:] if ci < len(r)]
            tengah.append(not dua_kolom and bool(isi) and max(len(s) for s in isi) <= 9)

        for ri, row in enumerate(rows):
            is_header = ri == 0
            for ci in range(ncols):
                cell = table.cell(ri, ci)
                p = cell.paragraphs[0]
                compact(p)
                if ci < len(row):
                    label = (dua_kolom or tanda_tangan) and ci == 0
                    self._inline(p, row[ci], bold=is_header or label, size=size)
                if is_header or tengah[ci] or (tanda_tangan and ci > 0):
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                if is_header:
                    set_cell_shading(cell, WARNA_JUDUL_TABEL)
            if is_header:
                set_repeat_header(table.rows[ri])
            else:
                set_cant_split(table.rows[ri])
            if tanda_tangan and teks_inline(row[0]) == "Tanda tangan":
                table.rows[ri].height = Cm(2.4)
        self.doc.add_paragraph().paragraph_format.space_after = Pt(2)

    @staticmethod
    def _auto_widths(rows, ncols, width, size):
        """Lebar minimum per kolom agar kata terpanjang tidak terpotong; sisa dibagi menurut panjang isi."""
        char_cm = 0.025 * size.pt
        minimum, extra = [], []
        for col in range(ncols):
            texts = [teks_inline(r[col]) for r in rows if col < len(r)]
            longest = max((len(t) for t in texts), default=1)
            longest_word = max((len(w) for t in texts for w in t.split()), default=1)
            minimum.append(Cm(longest_word * char_cm + 0.6))
            extra.append(max(min(longest, 60) - longest_word, 0))
        sisa = width - sum(minimum)
        if sisa <= 0:
            total = sum(minimum)
            return [int(width * m / total) for m in minimum]
        total_extra = sum(extra) or 1
        return [int(m + sisa * e / total_extra) for m, e in zip(minimum, extra)]

    # ---------- utama

    def build(self):
        self.sampul()
        self.render_file("pengesahan.md", False)
        self.daftar_isi()
        for relpath, landscape in BAGIAN:
            self.render_file(relpath, landscape)
        HASIL.mkdir(exist_ok=True)
        self.doc.save(OUTPUT)
        print(f"Tersimpan: {OUTPUT}")


def ekspor_pdf():
    """Ekspor PDF dengan LibreOffice (daftar isi diperbarui lebih dulu)."""
    pdf = OUTPUT.with_suffix(".pdf")
    hasil = subprocess.run(["/usr/bin/python3", str(EKSPOR_PDF), str(OUTPUT), str(pdf)],
                           capture_output=True, text=True, timeout=180)
    if hasil.returncode != 0:
        print(hasil.stdout, hasil.stderr, file=sys.stderr)
        raise SystemExit("Ekspor PDF gagal")
    print(f"Tersimpan: {pdf}")


if __name__ == "__main__":
    Builder().build()
    ekspor_pdf()
