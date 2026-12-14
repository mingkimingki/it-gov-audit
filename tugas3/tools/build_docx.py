"""Isi templat dosen (Rencana Audit dan Checklist Audit) dengan draf Markdown tugas 3.

Templat asli tidak diubah; hasilnya disimpan sebagai berkas baru.

Jalankan dari folder tugas3:
    ../.venv/bin/python tools/build_docx.py
"""

import copy
import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from markdown_it import MarkdownIt
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DRAF = ROOT / "draf"
TPL_RENCANA = ROOT / "template" / "Template Audit Plan TI.docx"
TPL_CHECKLIST = ROOT / "template" / "Template Checklist Audit TI.docx"
OUT_RENCANA = ROOT / "hasil" / "Rencana Audit EDM05 - Stasiun Meteorologi Nusantara Jaya.docx"
OUT_CHECKLIST = ROOT / "hasil" / "Checklist Audit EDM05 - Stasiun Meteorologi Nusantara Jaya.docx"
LOGO = ROOT.parent / "tugas2" / "draf" / "gambar" / "logo-bmnas.png"

PROGRAM_STUDI = "PROGRAM STUDI S2 PJJ INFORMATIKA"
WARNA_JUDUL_TABEL = "D9E2F3"
WARNA_JUDUL_CHECKLIST = "9CC2E5"  # sama dengan kepala tabel langkah pengujian di templat
INDENT_ISI = Cm(0.635)  # sejajar dengan teks judul bernomor di templat
A4_PENDEK, A4_PANJANG = Cm(21.0), Cm(29.7)
# Perbandingan lebar kolom tabel langkah pengujian (No, Komponen, Risiko, Langkah, Score, Pelaksana);
# diskalakan ke lebar teks halaman
LEBAR_LANGKAH = [Cm(1.2), Cm(5.4), Cm(1.6), Cm(9.0), Cm(2.6), Cm(3.06)]
# Lebar kolom tabel tim auditor (No, Nama, NIM, Peran, Jabatan); total = lebar teks A4 tegak
LEBAR_TIM = [Cm(1.0), Cm(4.4), Cm(2.4), Cm(3.0), Cm(5.12)]

MD = MarkdownIt("commonmark").enable("table")
KODE_DI_TEKS = re.compile(r"((?:PE|PA|KE|PS|FM)-EDM05(?:-\d+)?)")
NOMOR_LANGKAH = re.compile(r"^\s*\d+\)\s*")


# ---------------------------------------------------------------- markdown

def bagian(path, level=2):
    """Pisahkan berkas Markdown menjadi {judul: token} per judul tingkat `level`."""
    tokens = MD.parse(Path(path).read_text(encoding="utf-8"))
    hasil, judul, isi = {}, None, []
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        if tok.type == "heading_open" and int(tok.tag[1]) <= level:
            if judul is not None:
                hasil[judul] = isi
            judul = tokens[i + 1].content.strip() if int(tok.tag[1]) == level else None
            isi = []
            i += 3
            continue
        if judul is not None:
            isi.append(tok)
        i += 1
    if judul is not None:
        hasil[judul] = isi
    return hasil


def sub_bagian(tokens):
    """Pisahkan token satu bagian menjadi {judul tingkat 3: token}."""
    hasil, judul = {}, None
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        if tok.type == "heading_open" and tok.tag == "h3":
            judul = tokens[i + 1].content.strip()
            hasil[judul] = []
            i += 3
            continue
        if judul is not None:
            hasil[judul].append(tok)
        i += 1
    return hasil


def butir_daftar(tokens):
    """Inline token tiap butir daftar tingkat teratas."""
    hasil, depth = [], 0
    for k, tok in enumerate(tokens):
        if tok.type in ("bullet_list_open", "ordered_list_open"):
            depth += 1
        elif tok.type in ("bullet_list_close", "ordered_list_close"):
            depth -= 1
        elif tok.type == "inline" and depth == 1 and tokens[k - 1].type == "paragraph_open":
            hasil.append(tok)
    return hasil


def paragraf(tokens):
    """Inline token tiap paragraf di luar daftar dan tabel."""
    hasil, depth = [], 0
    for k, tok in enumerate(tokens):
        if tok.type.endswith("list_open"):
            depth += 1
        elif tok.type.endswith("list_close"):
            depth -= 1
        elif tok.type == "inline" and depth == 0 and tokens[k - 1].type == "paragraph_open":
            hasil.append(tok)
    return hasil


def baris_tabel(tokens):
    """Baris tabel pertama dalam token, termasuk baris judul; tiap sel berupa inline token."""
    rows, current = [], None
    for k, tok in enumerate(tokens):
        if tok.type == "tr_open":
            current = []
        elif tok.type in ("th_open", "td_open"):
            current.append(tokens[k + 1])
        elif tok.type == "tr_close":
            rows.append(current)
        elif tok.type == "table_close":
            break
    return rows


def teks(inline):
    return "".join(c.content for c in (inline.children or []) if c.type in ("text", "code_inline"))


def pecah_br(inline):
    """Pecah anak inline token pada <br> menjadi beberapa kelompok."""
    kelompok = [[]]
    for c in inline.children or []:
        if c.type == "html_inline" and c.content.lower().startswith("<br"):
            kelompok.append([])
        else:
            kelompok[-1].append(c)
    return kelompok


# ---------------------------------------------------------------- utilitas XML

def hapus(el):
    el.getparent().remove(el)


def bersihkan_id(el):
    """Buang w14:paraId/textId pada salinan agar tidak ganda."""
    for node in el.iter():
        for attr in list(node.attrib):
            if attr.endswith("}paraId") or attr.endswith("}textId"):
                del node.attrib[attr]
    return el


def salin_setelah(src_el, after_el):
    el = bersihkan_id(copy.deepcopy(src_el))
    after_el.addnext(el)
    return el


def set_cell_shading(cell, hex_color):
    tc_pr = cell._tc.get_or_add_tcPr()
    for lama in tc_pr.findall(qn("w:shd")):
        tc_pr.remove(lama)
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    # Urutan anak w:tcPr menurut skema: w:shd berada sebelum elemen-elemen berikut
    sesudah = [tc_pr.find(qn(t)) for t in ("w:noWrap", "w:tcMar", "w:textDirection",
                                            "w:tcFitText", "w:vAlign", "w:hideMark")]
    sesudah = [el for el in sesudah if el is not None]
    if sesudah:
        sesudah[0].addprevious(shd)
    else:
        tc_pr.append(shd)


def set_repeat_header(row):
    """Baris diulang sebagai kepala tabel bila tabel berlanjut ke halaman berikutnya."""
    tr_pr = row._tr.get_or_add_trPr()
    if tr_pr.find(qn("w:tblHeader")) is not None:
        return
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    tr_pr.append(el)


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


def kertas_a4(doc):
    """Ubah ukuran kertas templat (Letter) menjadi A4, orientasi dan margin tetap."""
    for section in doc.sections:
        if section.orientation == WD_ORIENT.LANDSCAPE:
            section.page_width, section.page_height = A4_PANJANG, A4_PENDEK
        else:
            section.page_width, section.page_height = A4_PENDEK, A4_PANJANG


def lebar_teks(doc):
    section = doc.sections[0]
    return section.page_width - section.left_margin - section.right_margin


def skala_tabel(table, lebar):
    """Skalakan seluruh lebar kolom dan sel (termasuk sel gabungan) agar total = `lebar`."""
    grid = table._tbl.tblGrid.findall(qn("w:gridCol"))
    total = sum(int(g.get(qn("w:w"))) for g in grid)
    faktor = (lebar / 635) / total  # 1 twip = 635 EMU
    for g in grid:
        g.set(qn("w:w"), str(round(int(g.get(qn("w:w"))) * faktor)))
    for tc_w in table._tbl.iter(qn("w:tcW")):
        if tc_w.get(qn("w:type")) in (None, "dxa"):
            tc_w.set(qn("w:w"), str(round(int(tc_w.get(qn("w:w"))) * faktor)))
    tbl_w = table._tbl.tblPr.find(qn("w:tblW"))
    if tbl_w is not None and tbl_w.get(qn("w:type")) == "dxa":
        tbl_w.set(qn("w:w"), str(round(lebar / 635)))


def nomor_halaman(doc, tanpa_sampul=False):
    """Footer berisi nomor halaman otomatis (field PAGE), rata tengah.

    tanpa_sampul=True: halaman pertama (sampul) tanpa nomor dan penomoran dimulai dari 0,
    sehingga halaman setelah sampul bernomor 1.
    """
    section = doc.sections[0]
    p = section.footer.paragraphs[0]
    compact(p)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for jenis, isi in (("begin", None), (None, "PAGE"), ("separate", None), (None, "1"), ("end", None)):
        run = p.add_run()
        run.font.size = Pt(10)
        if jenis:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), jenis)
            run._r.append(el)
        elif isi == "PAGE":
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = " PAGE "
            run._r.append(el)
        else:
            run.text = isi
    if not tanpa_sampul:
        return
    section.different_first_page_header_footer = True
    sect_pr = section._sectPr
    pg_num = OxmlElement("w:pgNumType")
    pg_num.set(qn("w:start"), "0")
    # Urutan anak w:sectPr menurut skema: w:pgNumType berada sebelum elemen-elemen berikut
    sesudah = [sect_pr.find(qn(t)) for t in ("w:cols", "w:formProt", "w:vAlign", "w:noEndnote", "w:titlePg",
                                             "w:textDirection", "w:bidi", "w:rtlGutter", "w:docGrid")]
    sesudah = [el for el in sesudah if el is not None]
    if sesudah:
        sesudah[0].addprevious(pg_num)
    else:
        sect_pr.append(pg_num)


def compact(paragraph):
    """Paragraf rapat tanpa indentasi (gaya Normal templat punya indentasi gantung)."""
    fmt = paragraph.paragraph_format
    fmt.left_indent = Cm(0)
    fmt.first_line_indent = Cm(0)
    fmt.space_before = Pt(0)
    fmt.space_after = Pt(0)
    fmt.line_spacing = 1.0


def tulis_teks(paragraph, text, rpr=None, bold=None, italic=None, size=None):
    """Tambahkan run; kode dokumen (mis. FM-EDM05-01) tidak dipotong di tanda hubung."""
    runs = []
    for part in KODE_DI_TEKS.split(text):
        if not part:
            continue
        run = paragraph.add_run()
        if rpr is not None:
            run._r.insert(0, copy.deepcopy(rpr))
        if KODE_DI_TEKS.fullmatch(part):
            for k, piece in enumerate(part.split("-")):
                if k:
                    run._r.append(OxmlElement("w:noBreakHyphen"))
                t = OxmlElement("w:t")
                t.text = piece
                run._r.append(t)
        else:
            run.text = part
        if bold is not None:
            run.bold = bold
        if italic is not None:
            run.italic = italic
        if size is not None:
            run.font.size = size
        runs.append(run)
    return runs


def tulis_inline(paragraph, children, rpr=None, bold=False, italic=False, size=None):
    """Tulis anak inline token markdown-it (tebal, miring, teks) ke paragraf."""
    b, it = bold, italic
    for child in children:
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
            tulis_teks(paragraph, child.content, rpr, bold=b or None, italic=it or None, size=size)


def rpr_pertama(paragraph):
    for r in paragraph._p.findall(qn("w:r")):
        rpr = r.find(qn("w:rPr"))
        if r.findtext(qn("w:t")) and rpr is not None:
            return rpr
    r = paragraph._p.find(qn("w:r"))
    return r.find(qn("w:rPr")) if r is not None else None


def kosongkan(paragraph):
    rpr = rpr_pertama(paragraph)
    rpr = copy.deepcopy(rpr) if rpr is not None else None
    for tag in ("w:r", "w:hyperlink", "w:proofErr"):
        for el in paragraph._p.findall(qn(tag)):
            hapus(el)
    return rpr


def ganti_teks(paragraph, text, **fmt):
    """Ganti isi paragraf templat dengan teks biasa, mempertahankan format run pertama."""
    rpr = kosongkan(paragraph)
    tulis_teks(paragraph, text, rpr, **fmt)


def ganti_inline(paragraph, children, **fmt):
    rpr = kosongkan(paragraph)
    tulis_inline(paragraph, children, rpr, **fmt)


def isi_daftar(doc, template_pars, items, olah=None):
    """Isi paragraf daftar bernomor di templat; salin paragraf terakhir bila butir lebih banyak."""
    contoh = copy.deepcopy(template_pars[-1]._p)
    sebelumnya = None
    for k, item in enumerate(items):
        if k < len(template_pars):
            p = template_pars[k]
        else:
            el = salin_setelah(contoh, sebelumnya._p)
            p = type(template_pars[0])(el, template_pars[0]._parent)
        children = item.children if hasattr(item, "children") else item
        if olah:
            children = olah(children)
        ganti_inline(p, children)
        sebelumnya = p
    for p in template_pars[len(items):]:
        hapus(p._p)
    return sebelumnya


def num_baru(doc, num_id_asal):
    """Buat w:num baru dari abstractNum yang sama, mulai lagi dari 1."""
    numbering = doc.part.numbering_part.element
    asal = next(n for n in numbering.findall(qn("w:num")) if n.get(qn("w:numId")) == str(num_id_asal))
    abstract_id = asal.find(qn("w:abstractNumId")).get(qn("w:val"))
    new_id = max(int(n.get(qn("w:numId"))) for n in numbering.findall(qn("w:num"))) + 1
    num = OxmlElement("w:num")
    num.set(qn("w:numId"), str(new_id))
    abstract = OxmlElement("w:abstractNumId")
    abstract.set(qn("w:val"), abstract_id)
    num.append(abstract)
    override = OxmlElement("w:lvlOverride")
    override.set(qn("w:ilvl"), "0")
    start = OxmlElement("w:startOverride")
    start.set(qn("w:val"), "1")
    override.append(start)
    num.append(override)
    numbering.append(num)
    return new_id


# ---------------------------------------------------------------- isi kaya (paragraf, daftar, tabel, gambar)

class IsiKaya:
    """Render token markdown ke posisi tertentu di dalam templat."""

    def __init__(self, doc, base_dir):
        self.doc = doc
        self.base_dir = base_dir
        section = doc.sections[0]
        self.lebar = section.page_width - section.left_margin - section.right_margin - INDENT_ISI
        self.tinggi = section.page_height - section.top_margin - section.bottom_margin

    def sisipkan(self, tokens, setelah_el):
        """Render token di akhir dokumen, lalu pindahkan ke posisi setelah `setelah_el`."""
        body = self.doc.element.body
        assert body[-1].tag == qn("w:sectPr")
        jumlah_lama = len(body)
        self._render(tokens)  # elemen baru masuk tepat sebelum w:sectPr
        baru = list(body)[jumlah_lama - 1:-1]
        posisi = setelah_el
        for el in baru:
            posisi.addnext(el)
            posisi = el
        return posisi

    def _paragraf(self, indent=True):
        p = self.doc.add_paragraph()
        fmt = p.paragraph_format
        fmt.space_before = Pt(2)
        fmt.space_after = Pt(4)
        fmt.first_line_indent = Cm(0)
        fmt.left_indent = INDENT_ISI if indent else Cm(0)
        return p

    def _render(self, tokens):
        list_stack = []
        i = 0
        while i < len(tokens):
            tok = tokens[i]
            t = tok.type
            if t == "heading_open":
                p = self._paragraf()
                p.paragraph_format.space_before = Pt(8)
                p.paragraph_format.keep_with_next = True
                tulis_inline(p, tokens[i + 1].children, bold=True, italic=tok.tag == "h4")
                i += 3
                continue
            if t in ("bullet_list_open", "ordered_list_open"):
                start = int(tok.attrGet("start") or 1)
                list_stack.append({"ordered": t == "ordered_list_open", "n": start - 1})
            elif t in ("bullet_list_close", "ordered_list_close"):
                list_stack.pop()
            elif t == "list_item_open":
                list_stack[-1]["n"] += 1
            elif t == "paragraph_open":
                inline = tokens[i + 1]
                gambar = [c for c in inline.children or [] if c.type == "image"]
                if gambar:
                    for img in gambar:
                        self._gambar(self.base_dir / img.attrGet("src"), img.content)
                    i += 3
                    continue
                p = self._paragraf()
                if list_stack:
                    info = list_stack[-1]
                    depth = len(list_stack)
                    fmt = p.paragraph_format
                    fmt.left_indent = INDENT_ISI + Cm(0.75 * depth)
                    fmt.first_line_indent = Cm(-0.6)
                    fmt.space_after = Pt(2)
                    fmt.tab_stops.add_tab_stop(INDENT_ISI + Cm(0.75 * depth))
                    p.add_run(f"{info['n']}.\t" if info["ordered"] else "•\t")
                tulis_inline(p, inline.children)
                i += 3
                continue
            elif t == "table_open":
                j = i
                while tokens[j].type != "table_close":
                    j += 1
                self._tabel(tokens[i:j + 1])
                i = j + 1
                continue
            i += 1

    def _gambar(self, path, keterangan):
        with Image.open(path) as im:
            w_px, h_px = im.size
        width = min(self.lebar, int((self.tinggi - Cm(3)) * w_px / h_px))
        p = self._paragraf()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_with_next = True
        p.add_run().add_picture(str(path), width=width)
        cap = self._paragraf()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = cap.add_run(f"Gambar: {keterangan}")
        r.italic = True
        r.font.size = Pt(9)

    def _tabel(self, toks):
        rows = baris_tabel(toks)
        ncols = max(len(r) for r in rows)
        table = self.doc.add_table(rows=len(rows), cols=ncols)
        table.style = "Table Grid"
        table.alignment = WD_TABLE_ALIGNMENT.RIGHT
        set_fixed_layout(table)
        size = Pt(9) if ncols >= 6 else Pt(10)
        set_widths(table, self._lebar_otomatis(rows, ncols, size))
        for ri, row in enumerate(rows):
            for ci in range(ncols):
                cell = table.cell(ri, ci)
                p = cell.paragraphs[0]
                compact(p)
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                if ci < len(row):
                    tulis_inline(p, row[ci].children, bold=ri == 0, size=size)
                if ri == 0:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    set_cell_shading(cell, WARNA_JUDUL_TABEL)
            if ri == 0:
                set_repeat_header(table.rows[ri])
        compact(self.doc.add_paragraph())

    def _lebar_otomatis(self, rows, ncols, size):
        """Lebar minimum per kolom agar kata terpanjang tidak terpotong; sisa dibagi menurut panjang isi."""
        char_cm = 0.025 * size.pt
        minimum, extra = [], []
        for col in range(ncols):
            texts = [teks(r[col]) for r in rows if col < len(r)]
            longest = max((len(t) for t in texts), default=1)
            longest_word = max((len(w) for t in texts for w in t.split()), default=1)
            minimum.append(Cm(longest_word * char_cm + 0.6))
            extra.append(max(min(longest, 45) - longest_word, 0))
        sisa = self.lebar - sum(minimum)
        if sisa <= 0:
            total = sum(minimum)
            return [int(self.lebar * m / total) for m in minimum]
        total_extra = sum(extra) or 1
        return [int(m + sisa * e / total_extra) for m, e in zip(minimum, extra)]


def tanpa_tambahan(judul):
    return judul.replace("(tambahan)", "").strip()


def isi_pengesahan(tokens, p_tempat, p_jabatan, p_nama, p_nik):
    nilai = {teks(r[0]): teks(r[1]) for r in baris_tabel(tokens)[1:]}
    ganti_teks(p_tempat, nilai["Tempat dan tanggal"])
    ganti_teks(p_jabatan, nilai["Jabatan"] + ",")
    ganti_teks(p_nama, nilai["Nama"])
    ganti_teks(p_nik, "NIK/NIM. " + nilai["NIK/NIM"])


# ---------------------------------------------------------------- rencana audit

def judul_bernomor(contoh_p, setelah_el, judul):
    """Sisipkan judul bernomor baru dengan format sama seperti judul templat."""
    el = salin_setelah(contoh_p._p, setelah_el)
    p = type(contoh_p)(el, contoh_p._parent)
    ganti_teks(p, judul)
    p.paragraph_format.keep_with_next = True
    return p


def build_rencana():
    doc = Document(TPL_RENCANA)
    kertas_a4(doc)
    nomor_halaman(doc, tanpa_sampul=True)
    P = list(doc.paragraphs)
    T = list(doc.tables)
    rencana = bagian(DRAF / "01-rencana-audit.md")
    lingkup = bagian(DRAF / "00-ruang-lingkup.md")
    kaya = IsiKaya(doc, DRAF)

    # Sampul
    ganti_teks(P[3], teks(paragraf(rencana["Judul Audit"])[0]))
    P[3].runs[0].bold = True
    kosongkan(P[6])
    P[6].add_run().add_picture(str(LOGO), height=Cm(4))
    ganti_teks(P[11], PROGRAM_STUDI)
    # Baris "KELOMPOK …." diganti daftar anggota kelompok (format baris disalin dari templat)
    sebelumnya = P[10]
    for k, inline in enumerate(butir_daftar(rencana["Sampul"])):
        if k == 0:
            p = P[10]
        else:
            el = salin_setelah(P[10]._p, sebelumnya._p)
            p = type(P[10])(el, P[10]._parent)
        ganti_teks(p, teks(inline))
        p.paragraph_format.space_before = Pt(0)
        sebelumnya = p
    el = salin_setelah(P[10]._p, sebelumnya._p)  # baris kosong sebelum nama program studi
    kosongkan(type(P[10])(el, P[10]._parent))

    # Judul bagian tidak boleh tertinggal sendirian di bawah halaman
    for k in (16, 19, 22, 26, 30, 39, 44, 45, 46):
        P[k].paragraph_format.keep_with_next = True

    # 1. Identitas Perusahaan
    kaya.sisipkan(rencana["Identitas Perusahaan"], P[17]._p)
    hapus(P[17]._p)

    # 2. Struktur Organisasi (+ RACI dari 00-ruang-lingkup.md)
    raci = lingkup["RACI EDM05"]
    potong = next(k for k, tok in enumerate(raci) if tok.type == "hr")
    sumber, raci = raci[potong + 1:], raci[:potong]
    judul_raci = MD.parse("### RACI EDM05\n")
    akhir = kaya.sisipkan(rencana["Struktur Organisasi"], P[20]._p)
    kaya.sisipkan(judul_raci + raci, akhir)
    hapus(P[20]._p)

    # 3. Dasar Pelaksanaan dan 4. Tujuan
    isi_daftar(doc, [P[23], P[24]], butir_daftar(rencana["Dasar Pelaksanaan Audit"]))
    isi_daftar(doc, [P[27], P[28]], butir_daftar(rencana["Tujuan Audit"]))

    # 5. Ruang Lingkup: deskripsi dari 00-ruang-lingkup.md
    isi_lingkup = []
    for judul in ("Kebutuhan Stakeholder", "Penurunan Tujuan (*Goals Cascade*)", "Pemilihan Proses",
                  "Proses EDM05 dalam COBIT 2019"):
        isi_lingkup += MD.parse(f"### {judul}\n") + lingkup[judul]
    kaya.sisipkan(isi_lingkup + sumber, P[31]._p)
    hapus(P[31]._p)
    sub = sub_bagian(rencana["Ruang Lingkup Audit"])
    isi_daftar(doc, [P[33], P[34]], butir_daftar(sub["Objek Audit"]))
    isi_daftar(doc, [P[36], P[37]], butir_daftar(sub["Yang Diaudit"]))
    ganti_teks(P[38], "Periode : " + teks(paragraf(sub["Periode"])[0]))

    # 6. Metode + bagian tambahan
    akhir = isi_daftar(doc, [P[41], P[42], P[43]], butir_daftar(rencana["Metode"]))._p
    for judul in ("Kriteria dan Teknik Penilaian (tambahan)", "Risiko Audit (tambahan)"):
        h = judul_bernomor(P[39], akhir, tanpa_tambahan(judul))
        akhir = kaya.sisipkan(rencana[judul], h._p)

    # 7. Susunan Tim Auditor
    for tabel in T:
        skala_tabel(tabel, lebar_teks(doc))
        set_repeat_header(tabel.rows[0])
    tim = baris_tabel(rencana["Susunan Anggota Tim Auditor"])
    ganti_teks(T[0].rows[0].cells[2].paragraphs[0], teks(tim[0][2]))
    set_widths(T[0], LEBAR_TIM)
    for row, data in zip(T[0].rows[1:], tim[1:]):
        for ci in (1, 2, 4):
            p = row.cells[ci].paragraphs[0]
            p.add_run(teks(data[ci]))
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT

    # 8. Jadwal
    jadwal = baris_tabel(rencana["Jadwal Pelaksanaan"])
    for row, data in zip(T[1].rows[1:], jadwal[1:]):
        if teks(data[0]):
            ganti_inline(row.cells[1].paragraphs[0], data[1].children)
            ganti_teks(row.cells[2].paragraphs[0], teks(data[2]))
    h = judul_bernomor(P[45], T[1]._tbl, "Rencana Komunikasi")
    kaya.sisipkan(rencana["Rencana Komunikasi (tambahan)"], h._p)

    # 9. Lain-lain
    lain = paragraf(rencana["Lain-Lain"])
    ganti_inline(P[47], lain[0].children)
    sebelumnya = P[47]
    for inline in lain[1:]:
        el = salin_setelah(P[47]._p, sebelumnya._p)
        sebelumnya = type(P[47])(el, P[47]._parent)
        ganti_inline(sebelumnya, inline.children)

    isi_pengesahan(rencana["Pengesahan"], P[50], P[51], P[55], P[56])
    satukan_halaman(P[50:57])
    doc.save(OUT_RENCANA)
    print(f"Tersimpan: {OUT_RENCANA}")


def satukan_halaman(paragraf_list):
    """Jaga beberapa paragraf (mis. blok tanda tangan) tetap di satu halaman."""
    for p in paragraf_list[:-1]:
        p.paragraph_format.keep_with_next = True


# ---------------------------------------------------------------- checklist audit

def baris_judul_info(tabel):
    """Tambahkan baris judul "Aspek | Uraian" pada tabel informasi pengujian (templat tidak punya),
    agar kepala tabel ikut diulang bila tabel bersambung ke halaman berikutnya."""
    contoh = tabel.rows[3]  # baris "Periode Pengujian": label 2 kolom gabungan + isi
    tr = bersihkan_id(copy.deepcopy(contoh._tr))
    tabel.rows[0]._tr.addprevious(tr)
    row = tabel.rows[0]
    for cell, text in ((row.cells[0], "Aspek"), (row.cells[-1], "Uraian")):
        for extra in cell.paragraphs[1:]:
            hapus(extra._p)
        p = cell.paragraphs[0]
        ganti_teks(p, text, bold=True)
        for run in p.runs:
            run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_cell_shading(cell, WARNA_JUDUL_CHECKLIST)
    tinggi = row._tr.trPr.find(qn("w:trHeight"))
    if tinggi is not None:
        row._tr.trPr.remove(tinggi)
    set_repeat_header(row)


def build_checklist():
    doc = Document(TPL_CHECKLIST)
    kertas_a4(doc)
    nomor_halaman(doc)
    P = list(doc.paragraphs)
    T = list(doc.tables)
    skala_tabel(T[0], lebar_teks(doc))  # tabel informasi pengujian: tanpa baris judul
    set_repeat_header(T[1].rows[0])
    for row in T[2].rows[:2]:  # "CHECK LIST AUDIT SISTEM INFORMASI" dan "NO | ITEM | Y | T | Keterangan"
        set_repeat_header(row)
    ck = bagian(DRAF / "02-checklist-audit.md")

    ganti_teks(P[0], teks(paragraf(ck["Judul"])[0]))
    ganti_teks(P[1], teks(paragraf(ck["Lingkup"])[0]))

    # Tabel informasi pengujian
    baris = {"Proses Bisnis": 0, "Sub Proses": 1, "Unit/Lokasi": 2, "Periode Pengujian": 3,
             "Tujuan Pengujian": 4, "Risiko": 5}
    for judul, tokens in sub_bagian(ck["Informasi Pengujian"]).items():
        cell = T[0].rows[baris[judul]].cells[2]
        isi_daftar(doc, list(cell.paragraphs), butir_daftar(tokens))

    baris_judul_info(T[0])

    # Petunjuk pengisian di antara kedua tabel
    ganti_inline(P[2], paragraf(ck["Petunjuk Pengisian"])[0].children, italic=True, size=Pt(9))
    P[2].paragraph_format.space_before = Pt(6)
    P[2].paragraph_format.space_after = Pt(6)

    # Tabel langkah pengujian
    tabel = T[1]
    data = baris_tabel(ck["Langkah Pengujian"])[1:]
    contoh_tr = copy.deepcopy(tabel.rows[1]._tr)
    while len(tabel.rows) - 1 < len(data):
        salin_setelah(contoh_tr, tabel.rows[-1]._tr)
    set_widths(tabel, LEBAR_LANGKAH)
    skala_tabel(tabel, lebar_teks(doc))
    for row, d in zip(tabel.rows[1:], data):
        c = row.cells
        ganti_teks(c[0].paragraphs[0], teks(d[0]))
        ganti_inline(c[1].paragraphs[0], d[1].children)
        ganti_teks(c[2].paragraphs[0], teks(d[2]))

        # Langkah: paragraf bernomor; tiap baris mulai lagi dari 1
        pars = c[3].paragraphs
        contoh = pars[0]
        for p in pars[1:]:
            hapus(p._p)
        num_id = num_baru(doc, contoh._p.pPr.numPr.numId.val)
        sebelumnya = None
        for k, children in enumerate(pecah_br(d[3])):
            if children and children[0].type == "text":
                children[0].content = NOMOR_LANGKAH.sub("", children[0].content)
            if k == 0:
                p = contoh
            else:
                el = salin_setelah(contoh._p, sebelumnya._p)
                p = type(contoh)(el, contoh._parent)
            p._p.pPr.numPr.numId.val = num_id
            ganti_inline(p, children)
            sebelumnya = p

        skor = c[4].paragraphs[0]
        ganti_teks(skor, teks(d[4]))
        for text in ("Ya / Tidak", "N / P / L / F"):
            el = salin_setelah(skor._p, c[4].paragraphs[-1]._p)
            ganti_teks(type(skor)(el, skor._parent), text)
        ganti_teks(c[5].paragraphs[0], teks(d[5]))
        for cell in c:
            for par in cell.paragraphs:
                par.alignment = WD_ALIGN_PARAGRAPH.LEFT

    isi_pengesahan(ck["Pengesahan"], P[4], P[5], P[8], P[9])
    satukan_halaman(P[4:10])

    # Check list audit sistem informasi (Ya/Tidak)
    tabel = T[2]
    skala_tabel(tabel, lebar_teks(doc))
    data = baris_tabel(ck["Check List Audit Sistem Informasi"])[1:]
    contoh_tr = copy.deepcopy(tabel.rows[-1]._tr)
    while len(tabel.rows) - 2 < len(data):
        salin_setelah(contoh_tr, tabel.rows[-1]._tr)
    for row, d in zip(tabel.rows[2:], data):
        c = row.cells
        ganti_teks(c[0].paragraphs[0], teks(d[0]))
        ganti_inline(c[1].paragraphs[0], d[1].children)
        ganti_inline(c[4].paragraphs[0], d[2].children)

    doc.save(OUT_CHECKLIST)
    print(f"Tersimpan: {OUT_CHECKLIST}")


if __name__ == "__main__":
    OUT_RENCANA.parent.mkdir(exist_ok=True)
    build_rencana()
    build_checklist()
