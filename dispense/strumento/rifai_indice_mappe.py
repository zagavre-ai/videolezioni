#!/usr/bin/env python3
"""Rifà SOLO l'indice di un PDF MAPPE già fatto (senza rifare le mappe dal video).

Uso: python3 rifai_indice_mappe.py FILE_MAPPE.pdf --materia "Letteratura italiana V" --titolo "Italo Svevo"

Prende le immagini già nel PDF (copertina = pagina 1, mappe = dalla pagina 3), rifà l'OCR, calcola la voce di ogni
mappa con le regole dello strumento (domanda in alto, oppure concetto centrale · ramo; mai «Mappa 1 di 2») e
riscrive il PDF con la stessa impaginazione. Il file viene sostituito solo alla fine (copia temporanea prima).
"""
import argparse, glob, io, os, shutil, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dispensa_mazzotti as D
from PIL import Image


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf"); ap.add_argument("--materia", required=True); ap.add_argument("--titolo", required=True)
    a = ap.parse_args()
    tmp = tempfile.mkdtemp()
    subprocess.run(["pdfimages", "-j", a.pdf, tmp + "/i"], check=True)
    # una immagine per pagina, nell'ordine: pagina 1 copertina, pagina 2 (indice) non ha immagini
    ims = sorted(glob.glob(tmp + "/i-*"))
    if len(ims) < 2:
        print("niente da fare:", a.pdf); return
    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR()
    D.TITOLO_LEZ = a.titolo
    D.CROP_BASSO = 0; D.SH = D.SW * 1080 / 1920
    cimg = Image.open(ims[0]).convert("RGB")
    cop = (cimg, D.ocr_pagina(ocr, cimg), "C", "COPERTINA", "", False)
    mappe, voci = [], []
    for f in ims[1:]:
        im = Image.open(f).convert("RGB")
        rr = D.ocr_pagina(ocr, im)
        mappe.append((im, rr, "M", "MAPPA", "", False))
        voci.append((D.titolo_mappa(rr, im), len(mappe) - 1))
    class A: pass
    aa = A(); aa.materia = a.materia; aa.titolo = a.titolo
    out = os.path.join(tmp, "nuovo.pdf")
    D.scrivi(out, aa, cop, mappe, "Mappe", voci, "MAPPE")
    shutil.move(out, a.pdf)
    shutil.rmtree(tmp, ignore_errors=True)
    print("indice rifatto:", a.pdf, [v[0] for v in voci])


if __name__ == "__main__":
    main()
