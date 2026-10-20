"""Gabungkan draf Markdown EDM05 menjadi satu dokumen Word (.docx).

Jalankan dari folder tugas2:
    ../.venv/bin/python tools/build_docx.py
"""

import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from markdown_it import MarkdownIt
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DRAF = ROOT / "draf"
OUTPUT = ROOT / "EDM05 - Stasiun Meteorologi Nusantara Jaya.docx"

NAMA_INSTANSI = "BADAN METEOROLOGI NASIONAL"
NAMA_STASIUN = "STASIUN METEOROLOGI KELAS II BANDARA NUSANTARA JAYA"
LOGO = DRAF / "gambar" / "logo-bmnas.png"
JUDUL_HEADER = "Dokumen Tata Kelola EDM05 – Stasiun Meteorologi Kelas II Bandara Nusantara Jaya"
FONT = "Times New Roman"
FONT_MONO = "Courier New"

# (berkas, judul pengganti untuk heading level 1, orientasi landscape?)
BAGIAN_UTAMA = [
    ("00-profil-studi-kasus.md", None, False),
    ("01-introduction.md", None, False),
    ("02-mapping-controls.md", None, False),
    ("03-mapping-documents.md", None, True),
]
BAGIAN_APPENDIX = [
    ("appendix/pedoman.md", "Appendix A – Pedoman", False),
    ("appendix/panduan.md", "Appendix B – Panduan", False),
    ("appendix/kebijakan.md", "Appendix C – Kebijakan", False),
    ("appendix/prosedur.md", "Appendix D – Prosedur", True),
    ("appendix/formulir.md", "Appendix E – Formulir", True),
]

KODE_DOKUMEN = re.compile(r"^((?:PE|PA|KE|PS|FM)-EDM05(?:-\d+)?)\s+(.*)$")
KODE_DI_TEKS = re.compile(r"((?:PE|PA|KE|PS|FM)-EDM05(?:-\d+)?)")

A4_PENDEK, A4_PANJANG = Cm(21.0), Cm(29.7)
MARGIN = Cm(2.54)
MARGIN_ATAS_KOP = Cm(3.8)
WARNA_JUDUL_TABEL = "D9E2F3"


# ---------------------------------------------------------------- utilitas XML

def set_cell_shading(cell, hex_color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tc_pr.append(shd)


def set_repeat_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    tr_pr.append(el)


def set_fixed_layout(table):
    tbl_pr = table._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tbl_pr.append(layout)


def set_widths(table, widths):
    """Atur lebar kolom pada grid tabel dan pada setiap sel."""
    for col, w in zip(table.columns, widths):
        col.width = w
    for row in table.rows:
        for cell, w in zip(row.cells, widths):
            cell.width = w


def add_field(paragraph, instr, size=None, bold=False):
    """Sisipkan field Word (PAGE, TOC, dll.)."""
    def run_with(el):
        run = paragraph.add_run()
        run.bold = bold
        if size:
            run.font.size = size
        run._r.append(el)
        return run

    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    run_with(begin)
    text = OxmlElement("w:instrText")
    text.set(qn("xml:space"), "preserve")
    text.text = instr
    run_with(text)
    sep = OxmlElement("w:fldChar")
    sep.set(qn("w:fldCharType"), "separate")
    run_with(sep)
    placeholder = paragraph.add_run("1" if "PAGE" in instr else "Klik kanan lalu pilih Update Field untuk menampilkan daftar isi.")
    placeholder.bold = bold
    if size:
        placeholder.font.size = size
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run_with(end)


def set_run_font(run, name):
    run.font.name = name
    r_pr = run._r.get_or_add_rPr()
    r_fonts = r_pr.find(qn("w:rFonts"))
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.append(r_fonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        r_fonts.set(qn(attr), name)


def add_text(paragraph, text):
    """Tambahkan teks; tanda hubung di dalam kode dokumen dibuat tidak terpotong."""
    runs = []
    for part in KODE_DI_TEKS.split(text):
        if not part:
            continue
        run = paragraph.add_run()
        if KODE_DI_TEKS.fullmatch(part):
            pieces = part.split("-")
            for k, piece in enumerate(pieces):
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


# ---------------------------------------------------------------- pembangun

class Builder:
    def __init__(self):
        self.doc = Document()
        self.md = MarkdownIt("commonmark").enable("table")
        self.landscape = False
        self.in_pengesahan = False
        self.pengesahan_tables = 0
        self._setup_styles()
        self._setup_first_section()

    # ---------- gaya dan halaman

    def _setup_styles(self):
        styles = self.doc.styles
        normal = styles["Normal"]
        normal.font.name = FONT
        normal.font.size = Pt(12)
        normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        normal.paragraph_format.space_after = Pt(6)
        normal.paragraph_format.line_spacing = 1.15

        ukuran = {1: 16, 2: 14, 3: 12, 4: 12}
        for level, size in ukuran.items():
            style = styles[f"Heading {level}"]
            style.font.name = FONT
            style.font.size = Pt(size)
            style.font.bold = True
            style.font.italic = level == 4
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

        settings = self.doc.settings.element
        update = OxmlElement("w:updateFields")
        update.set(qn("w:val"), "true")
        settings.append(update)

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

    def _setup_first_section(self):
        self._apply_page(self.doc.sections[0], False)

    @property
    def text_width(self):
        section = self.doc.sections[-1]
        return section.page_width - section.left_margin - section.right_margin

    def new_section(self, landscape=False, kop=None):
        """Mulai halaman baru dengan header sendiri.

        kop=None  → header berisi judul dokumen dan nomor halaman
        kop=(kode, judul) → header berupa kop dokumen terkendali
        kop=False → tanpa header
        """
        section = self.doc.add_section(WD_SECTION.NEW_PAGE)
        self._apply_page(section, landscape)
        self.landscape = landscape
        header = section.header
        header.is_linked_to_previous = False
        for p in header.paragraphs:
            p.text = ""
        if kop is False:
            return
        if kop:
            section.top_margin = MARGIN_ATAS_KOP
        if kop is None:
            p = header.paragraphs[0]
            run = p.add_run(JUDUL_HEADER + "  |  Halaman ")
            run.font.size = Pt(9)
            add_field(p, "PAGE", size=Pt(9))
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            return
        self._kop(header, *kop)

    def _kop(self, header, kode, judul):
        width = self.text_width
        table = header.add_table(rows=1, cols=3, width=width)
        table.style = "Table Grid"
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_fixed_layout(table)
        widths = [Cm(2.8), width - Cm(2.8) - Cm(5.6), Cm(5.6)]
        set_widths(table, widths)

        logo, tengah, kanan = table.rows[0].cells
        p = logo.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        if LOGO.exists():
            p.add_run().add_picture(str(LOGO), height=Cm(1.7))
        else:
            r = p.add_run("LOGO")
            r.bold = True
            r.font.size = Pt(10)
        for cell in (logo, tengah):
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

        p = tengah.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(NAMA_INSTANSI)
        r.bold = True
        r.font.size = Pt(9)
        p = tengah.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(NAMA_STASIUN)
        r.bold = True
        r.font.size = Pt(10)
        p = tengah.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(judul.upper())
        r.bold = True
        r.font.size = Pt(10)

        baris = [("No. Dokumen", kode), ("Rilis", "00"), ("Revisi", "00")]
        first = True
        for label, nilai in baris:
            p = kanan.paragraphs[0] if first else kanan.add_paragraph()
            first = False
            r = p.add_run(f"{label}\t: {nilai}")
            r.font.size = Pt(9)
        p = kanan.add_paragraph()
        r = p.add_run("Halaman\t: ")
        r.font.size = Pt(9)
        add_field(p, "PAGE", size=Pt(9))

        for cell in table.rows[0].cells:
            for para in cell.paragraphs:
                compact(para)
                para.paragraph_format.tab_stops.add_tab_stop(Cm(2.2))
        for p in header.paragraphs:
            compact(p)

    # ---------- halaman khusus

    def cover(self):
        doc = self.doc
        for _ in range(2):
            doc.add_paragraph()
        if LOGO.exists():
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run().add_picture(str(LOGO), height=Cm(3.5))
            doc.add_paragraph()
        for text, size, bold in [
            ("DOKUMEN TATA KELOLA PROSES TI", 20, True),
            ("UNTUK MEMASTIKAN TRANSPARANSI STAKEHOLDER", 20, True),
            ("BERDASARKAN COBIT 5", 20, True),
            ("", 12, False),
            ("EDM05 – Ensure Stakeholder Transparency", 14, False),
            ("", 12, False),
            ("Studi Kasus:", 14, False),
            ("Badan Meteorologi Nasional", 14, True),
            ("Stasiun Meteorologi Kelas II Bandara Nusantara Jaya", 16, True),
        ]:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(text)
            r.font.size = Pt(size)
            r.bold = bold
        for _ in range(5):
            doc.add_paragraph()
        for text in ["Disusun untuk memenuhi Tugas 2", "Mata Kuliah: ……………………", "", "Disusun oleh:", "…………………… (NIM ……………)", "", "2026"]:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run(text)

    def daftar_isi(self):
        self.new_section(kop=False)
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run("DAFTAR ISI")
        r.bold = True
        r.font.size = Pt(16)
        add_field(self.doc.add_paragraph(), 'TOC \\o "1-2" \\h \\z \\u')

    def histori_perubahan(self):
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        r = p.add_run("Histori Perubahan Dokumen")
        r.bold = True
        header = ["No. Rilis", "No. Revisi", "Halaman", "T, M, X*", "Deskripsi Perubahan"]
        rows = [[(h, True) for h in header]] + [[("", False)] * 5 for _ in range(3)]
        self._table_from_cells(rows, [None] * 5, weights=[2, 2, 2, 2, 8])
        p = self.doc.add_paragraph()
        r = p.add_run("* T: Penambahan – M: Modifikasi – X: Penghapusan")
        r.italic = True
        r.font.size = Pt(9)

    # ---------- render markdown

    def render_file(self, relpath, judul_h1, landscape):
        text = (DRAF / relpath).read_text(encoding="utf-8")
        if relpath.endswith("formulir.md"):
            # Contoh kop di awal formulir.md digantikan kop di header tiap formulir.
            text = re.sub(r"Setiap formulir menggunakan kop berikut\.\n\n(\|.*\n)+", "", text)
        tokens = self.md.parse(text)
        appendix = judul_h1 is not None
        base_dir = (DRAF / relpath).parent

        if not appendix:
            self.new_section(landscape=landscape)
        i = 0
        list_stack = []
        quote = False
        while i < len(tokens):
            tok = tokens[i]
            t = tok.type
            if t == "heading_open":
                level = int(tok.tag[1])
                inline = tokens[i + 1]
                content = inline.content.strip()
                if appendix and level == 1:
                    # Halaman pembatas tiap jenis dokumen appendix
                    self.new_section(landscape=False, kop=None)
                    self.doc.add_heading(judul_h1, level=1)
                    i += 3
                    continue
                m = KODE_DOKUMEN.match(content) if appendix and level == 2 else None
                if m:
                    self.new_section(landscape=landscape, kop=(m.group(1), m.group(2)))
                    self.in_pengesahan = False
                h = self.doc.add_heading(level=min(level, 4))
                self._inline(h, inline)
                if level == 3:
                    self.in_pengesahan = content.lower() == "lembar pengesahan" and appendix
                    self.pengesahan_tables = 0
                i += 3
                continue
            if t in ("bullet_list_open", "ordered_list_open"):
                start = int(tok.attrGet("start") or 1)
                list_stack.append({"ordered": t == "ordered_list_open", "n": start - 1, "new_item": False})
            elif t in ("bullet_list_close", "ordered_list_close"):
                list_stack.pop()
            elif t == "list_item_open":
                list_stack[-1]["n"] += 1
                list_stack[-1]["new_item"] = True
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
                    fmt.space_after = Pt(2)
                    if info["new_item"]:
                        p.add_run(f"{info['n']}.\t" if info["ordered"] else "•\t")
                        info["new_item"] = False
                    else:
                        fmt.first_line_indent = Cm(0)
                    fmt.tab_stops.add_tab_stop(Cm(0.75 * depth))
                if quote:
                    p.paragraph_format.left_indent = Cm(0.75)
                self._inline(p, inline, italic=quote)
                i += 3
                continue
            elif t in ("fence", "code_block"):
                lines = tok.content.rstrip("\n").split("\n")
                for n, line in enumerate(lines):
                    p = self.doc.add_paragraph()
                    compact(p)
                    # Jaga agar diagram tidak terpotong ke halaman berikutnya
                    p.paragraph_format.keep_with_next = n < len(lines) - 1
                    r = p.add_run(line)
                    set_run_font(r, FONT_MONO)
                    r.font.size = Pt(8)
                self.doc.add_paragraph()
            elif t == "table_open":
                j = i
                while tokens[j].type != "table_close":
                    j += 1
                self._table(tokens[i:j + 1])
                i = j + 1
                if self.in_pengesahan:
                    self.pengesahan_tables += 1
                    if self.pengesahan_tables == 2:
                        self.histori_perubahan()
                        self.in_pengesahan = False
                continue
            i += 1

    def _gambar(self, path, keterangan):
        """Sisipkan gambar selebar mungkin tanpa melebihi tinggi halaman, beserta keterangannya."""
        with Image.open(path) as im:
            w_px, h_px = im.size
        section = self.doc.sections[-1]
        max_h = section.page_height - section.top_margin - section.bottom_margin - Cm(1.6)
        width = min(self.text_width, int(max_h * w_px / h_px))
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
            elif ct in ("text", "code_inline", "html_inline"):
                for r in add_text(paragraph, child.content):
                    r.bold = b or None
                    r.italic = it or None
                    if size:
                        r.font.size = size
                    if ct == "code_inline":
                        set_run_font(r, FONT_MONO)

    def _table(self, toks):
        rows, aligns, current = [], [], None
        header_done = False
        for k, tok in enumerate(toks):
            if tok.type == "tr_open":
                current = []
            elif tok.type in ("th_open", "td_open"):
                style = tok.attrGet("style") or ""
                if not header_done:
                    aligns.append("center" if "center" in style else None)
                current.append((toks[k + 1], tok.type == "th_open"))
            elif tok.type == "tr_close":
                rows.append(current)
                header_done = True
        self._table_from_cells(rows, aligns)

    def _table_from_cells(self, rows, aligns, weights=None):
        ncols = max(len(r) for r in rows)
        table = self.doc.add_table(rows=len(rows), cols=ncols)
        table.style = "Table Grid"
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_fixed_layout(table)

        def text_of(cell):
            c = cell[0]
            return c if isinstance(c, str) else c.content

        size = Pt(9) if (ncols >= 6 or self.landscape) else Pt(10)
        width = self.text_width
        if weights is None:
            widths = self._auto_widths(rows, ncols, text_of, width, size)
        else:
            total = sum(weights)
            widths = [int(width * w / total) for w in weights]
        set_widths(table, widths)

        for ri, row in enumerate(rows):
            is_header = ri == 0
            for ci in range(ncols):
                cell = table.cell(ri, ci)
                p = cell.paragraphs[0]
                compact(p)
                if ci < len(row):
                    content, is_th = row[ci]
                    if isinstance(content, str):
                        r = p.add_run(content)
                        r.font.size = size
                        r.bold = is_th or None
                    else:
                        self._inline(p, content, bold=is_th, size=size)
                if aligns[ci] == "center" or is_header:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if (aligns[ci] == "center" or is_header) else None
                if is_header:
                    set_cell_shading(cell, WARNA_JUDUL_TABEL)
            if is_header:
                set_repeat_header(table.rows[ri])
        self.doc.add_paragraph().paragraph_format.space_after = Pt(2)

    @staticmethod
    def _auto_widths(rows, ncols, text_of, width, size):
        """Lebar minimum per kolom agar kata terpanjang tidak terpotong,
        sisa lebar dibagi menurut panjang isi kolom."""
        char_cm = 0.025 * size.pt  # perkiraan lebar satu huruf tebal (cm)
        padding_cm = 0.6
        minimum, extra = [], []
        for col in range(ncols):
            texts = [text_of(r[col]) for r in rows if col < len(r)]
            longest = max((len(t) for t in texts), default=1)
            longest_word = max((len(w) for t in texts for w in t.split()), default=1)
            minimum.append(Cm(longest_word * char_cm + padding_cm))
            extra.append(max(min(longest, 45) - longest_word, 0))
        sisa = width - sum(minimum)
        if sisa <= 0:
            total = sum(minimum)
            return [int(width * m / total) for m in minimum]
        total_extra = sum(extra) or 1
        return [int(m + sisa * e / total_extra) for m, e in zip(minimum, extra)]

    # ---------- utama

    def build(self):
        self.cover()
        self.daftar_isi()
        for relpath, judul, landscape in BAGIAN_UTAMA:
            self.render_file(relpath, judul, landscape)
        for relpath, judul, landscape in BAGIAN_APPENDIX:
            self.render_file(relpath, judul, landscape)
        self.doc.save(OUTPUT)
        print(f"Tersimpan: {OUTPUT}")


if __name__ == "__main__":
    Builder().build()
