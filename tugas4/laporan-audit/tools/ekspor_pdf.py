"""Ekspor .docx ke PDF dengan LibreOffice; daftar isi (field TOC) diperbarui lebih dulu.

Dijalankan dengan python3 sistem (butuh modul `uno` dari LibreOffice):
    /usr/bin/python3 tools/ekspor_pdf.py <masukan.docx> <keluaran.pdf>
"""

import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import uno
from com.sun.star.beans import PropertyValue


def prop(nama, nilai):
    p = PropertyValue()
    p.Name, p.Value = nama, nilai
    return p


def main(masukan, keluaran):
    profil = tempfile.mkdtemp(prefix="lo-profil-")
    pipa = f"ekspor_pdf_{os.getpid()}"
    proses = subprocess.Popen([
        "soffice", "--headless", "--invisible", "--nologo", "--norestore",
        f"-env:UserInstallation=file://{profil}",
        f"--accept=pipe,name={pipa};urp;StarOffice.ComponentContext",
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        lokal = uno.getComponentContext()
        resolver = lokal.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", lokal)
        for _ in range(60):
            try:
                ctx = resolver.resolve(f"uno:pipe,name={pipa};urp;StarOffice.ComponentContext")
                break
            except Exception:  # LibreOffice belum siap
                time.sleep(0.5)
        else:
            raise SystemExit("LibreOffice tidak dapat dihubungi")
        desktop = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
        doc = desktop.loadComponentFromURL(uno.systemPathToFileUrl(str(Path(masukan).resolve())),
                                           "_blank", 0, (prop("Hidden", True),))
        indeks = doc.getDocumentIndexes()
        for k in range(indeks.getCount()):
            indeks.getByIndex(k).update()
        doc.getTextFields().refresh()
        doc.storeToURL(uno.systemPathToFileUrl(str(Path(keluaran).resolve())),
                       (prop("FilterName", "writer_pdf_Export"),))
        doc.close(True)
        try:
            desktop.terminate()
        except Exception:  # koneksi terputus saat LibreOffice berhenti
            pass
    finally:
        try:
            proses.wait(timeout=20)
        except subprocess.TimeoutExpired:
            proses.kill()
        shutil.rmtree(profil, ignore_errors=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
