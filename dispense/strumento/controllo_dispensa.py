#!/usr/bin/env python3
"""Controllo DURO di una dispensa (o di un PDF MAPPE) del Centro Studi Telesio.

Uso: python3 controllo_dispensa.py FILE.pdf [FILE2.pdf ...] [--json esito.json] [--foglio DIR]

Per ogni pagina controlla:
  DOCENTE_NOME   nel testo (strato invisibile/OCR) compaiono «Prof», «Mazzotti», «Caputi», «Piera», «Giorgio»
  DOCENTE_VOLTO  un volto nella pagina (rilevatore OpenCV), escluse copertina e pagine con foto d'epoca? -> si segnala sempre: lo guarda una persona
  FASCIA_GIALLA  un rettangolo giallo pieno (#FFE600) nella colonna destra, dove sta la fascia del nome
  BUCO_BIANCO    pagina scura (scheda blu) con un rettangolo bianco nella colonna destra
  PAGINA_VUOTA   schermata quasi uniforme
  SBIADITA       schermata presa durante una dissolvenza (grigia, slavata)
  RIQUADRO_DOCENTE riquadro 4:3 o tondo del docente (pelle nella parte alta della colonna destra)
  NUMERO_LEZIONE «Lezione N» / «Lez. N» nella copertina o nel piè di pagina
  QUIZ           pagine di quiz/verifica finale («domande», «80%», «verifica finale»)
Esito: OK solo se nessun errore. Scrive un foglio di miniature con le pagine segnalate cerchiate di rosso.
"""
import argparse, json, os, re, subprocess, sys, tempfile, glob
import numpy as np
from PIL import Image, ImageDraw

DOCENTE = re.compile(r"\bprof\.?(ssa)?\b|mazzotti|caputi", re.I)
NUMLEZ = re.compile(r"\blez(ione|\.)?[ \t]*\d+", re.I)   # stessa riga: «della lezione» + a capo + «1 · …» non è un numero di lezione
QUIZ = re.compile(r"verifica finale|almeno l'?80|80\s?%.*domand|domande.*80\s?%|\bquiz\b|sbarramento", re.I)
FINE = re.compile(r"fine della lezione|fine della (prima |seconda )?parte|grazie per|ci vediamo|arrivederci", re.I)

try:
    import cv2
    FACE = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    if FACE.empty():   # opencv senza i modelli: si usa la copia accanto a questo file
        FACE = cv2.CascadeClassifier(os.path.join(os.path.dirname(os.path.abspath(__file__)), "haarcascade_frontalface_default.xml"))
    if FACE.empty():
        FACE = None
except Exception:
    FACE = None


def testi(pdf, n):
    out = []
    for p in range(1, n + 1):
        t = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), "-layout", pdf, "-"], capture_output=True, text=True).stdout
        out.append(t)
    return out


def npag(pdf):
    t = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
    return int(re.search(r"Pages:\s+(\d+)", t).group(1))


def analizza(img, mappa=False):
    """img: PIL RGB della pagina A4 (resa a ~60 dpi). Ritorna lista di codici."""
    a = np.asarray(img.convert("RGB"), dtype=np.int16)
    H, W, _ = a.shape
    # zona schermata: margini 10 mm su 297 -> ~3.4%; escludo piè di pagina (ultimo 12%)
    x0, x1, y0, y1 = int(W * .034), int(W * .966), int(H * .05), int(H * .86)
    s = a[y0:y1, x0:x1]
    sh, sw, _ = s.shape
    err = []
    lum = s.mean(axis=2)
    if lum.std() < 6:
        err.append("PAGINA_VUOTA")
    # colonna destra (dove stanno riquadro/tondo e fascia): ultimo 25% della schermata, metà alta
    col = s[: int(sh * .75), int(sw * .74):]
    R, G, B = col[..., 0], col[..., 1], col[..., 2]
    giallo = (R > 225) & (G > 200) & (B < 90)
    # (M1, 31/12) la fascia del docente ha il nome scritto sopra (scritte scure dentro il giallo); un quadrato
    # giallo pieno di un dipinto o di una grafica (es. Mondrian in copertina) non ha scritte
    righe_g = np.where(giallo.mean(axis=1) > 0.35)[0]
    scritte = False
    if len(righe_g):
        cg = np.where(giallo[righe_g].any(axis=0))[0]
        box_ = col[righe_g.min():righe_g.max() + 1, cg.min():cg.max() + 1]
        scritte = (box_.max(axis=2) < 110).mean() > 0.03
        # (M1) sopra la fascia del docente c'è sempre il suo riquadro (foto): se sopra è fondo uniforme è un
        # riquadro giallo di un'animazione, non la fascia
        y0_ = righe_g.min(); h_ = int(sh * .15)
        if y0_ > sh * .62:        # la fascia del docente sta a metà altezza, mai in basso
            scritte = False
        sopra = col[max(0, y0_ - h_):max(0, y0_ - 3), cg.min():cg.max() + 1]
        if sopra.size == 0 or sopra.mean(axis=2).std() < 18 or (sopra.min(axis=2) < 225).mean() < 0.5:
            scritte = False
    if not mappa and giallo.mean() > 0.012 and scritte:
        # fascia piena: almeno una riga lunga di giallo
        righe = giallo.mean(axis=1)
        # (M1) fascia PIENA: almeno 3 righe di seguito (i bordi gialli sottili delle card sono righe isolate)
        run_ = best_ = 0
        for v_ in (righe > 0.35):
            run_ = run_ + 1 if v_ else 0
            best_ = max(best_, run_)
        if best_ >= 3:
            err.append("FASCIA_GIALLA")
    sinistra = lum[:, : int(sw * .70)]
    if sinistra.mean() < 100:
        # righe della schermata scura (escludo i margini bianchi della pagina)
        cx = int(W * .40)
        rr = [y for y in range(H) if a[y, cx].mean() < 110]
        if rr:
            t0, t1 = rr[0], rr[-1]
            hh = t1 - t0
            box = a[t0 + int(hh * .15): t0 + int(hh * .45), x0 + int(sw * .76): x0 + int(sw * .95)]
            if box.size and (box.min(axis=2) > 235).mean() > 0.92:
                err.append("BUCO_BIANCO")
    # (M2) dissolvenza su scheda scura: niente testo chiaro nella parte centrale della schermata
    c_ = a[int(H * .15):int(H * .80), int(W * .06):int(W * .94)].mean(axis=2)
    if c_.mean() < 100 and np.percentile(c_, 99.9) < 140:
        err.append("SBIADITA")
    sat = (s.max(axis=2) - s.min(axis=2)).mean()
    if 100 < lum.mean() < 225 and (lum > 235).mean() < 0.30 and sat < 10:
        err.append("SBIADITA")
    # riquadro/tondo del docente: pelle nella parte alta della colonna destra
    zona = s[int(sh * .08): int(sh * .50), int(sw * .74): int(sw * .99)]
    r, g, b = zona[..., 0], zona[..., 1], zona[..., 2]
    pelle = (r > 95) & (g > 40) & (b > 20) & (r > g) & (r > b) & ((r - g) > 15) & ((r - b) > 15)
    # (M1, 31/12) il riquadro del docente ha sempre sotto la fascia gialla del nome: «pelle» nella colonna destra
    # senza nessuna traccia di fascia è un dipinto o una foto della lezione (es. Turner), non il docente
    traccia_fascia = ((giallo.mean(axis=1) > 0.25).sum() >= 2) and scritte
    if not mappa and pelle.mean() > 0.04 and traccia_fascia:
        err.append("RIQUADRO_DOCENTE")
    if FACE is not None:
        g = cv2.cvtColor(np.asarray(img.convert("RGB"), dtype=np.uint8), cv2.COLOR_RGB2GRAY)
        f = FACE.detectMultiScale(g, scaleFactor=1.1, minNeighbors=6, minSize=(int(W * .035), int(W * .035)))
        if len(f):
            err.append("VOLTO")
    return err


def controlla(pdf, foglio=None, dpi=60):
    n = npag(pdf)
    tx = testi(pdf, n)
    tmp = tempfile.mkdtemp()
    subprocess.run(["pdftoppm", "-r", str(dpi), "-png", pdf, tmp + "/p"], check=True)
    files = sorted(glob.glob(tmp + "/p-*.png"))
    pagine = []
    for i, f in enumerate(files):
        img = Image.open(f)
        t = tx[i] if i < len(tx) else ""
        mappa = pdf.upper().endswith("MAPPE.PDF") or bool(re.search(r"legenda", t, re.I))
        e = analizza(img, mappa)
        if DOCENTE.search(t):
            e.append("DOCENTE_NOME:" + DOCENTE.search(t).group(0))
        if (i == 0 or True) and NUMLEZ.search(t):
            e.append("NUMERO_LEZIONE:" + NUMLEZ.search(t).group(0))
        if QUIZ.search(t):
            e.append("QUIZ")
        if FINE.search(t):
            e.append("FINE_LEZIONE")
        pagine.append({"pagina": i + 1, "errori": e})
    # VOLTO da solo può essere una foto d'epoca (autori, personaggi): non blocca, ma va guardato
    bloccanti = [p for p in pagine if any(not x.startswith("VOLTO") for x in p["errori"])]
    da_guardare = [p for p in pagine if p["errori"] == ["VOLTO"]]
    if foglio:
        os.makedirs(foglio, exist_ok=True)
        ims = [Image.open(f).convert("RGB") for f in files]
        w, h = ims[0].size
        sc = 200 / w
        tw, th = int(w * sc), int(h * sc)
        cols = 8
        rows = (len(ims) + cols - 1) // cols
        M = Image.new("RGB", (cols * tw, rows * (th + 14)), "white")
        d = ImageDraw.Draw(M)
        for i, im in enumerate(ims):
            x, y = (i % cols) * tw, (i // cols) * (th + 14)
            M.paste(im.resize((tw, th)), (x, y))
            er = pagine[i]["errori"]
            col = (220, 0, 0) if any(not z.startswith("VOLTO") for z in er) else ((255, 150, 0) if er else None)
            if col:
                d.rectangle([x, y, x + tw - 1, y + th - 1], outline=col, width=4)
            d.text((x + 3, y + th + 1), str(i + 1) + (" " + ",".join(z.split(":")[0] for z in er) if er else ""), fill=(0, 0, 0))
        M.save(os.path.join(foglio, os.path.basename(pdf).replace(".pdf", "_foglio.jpg")), quality=80)
    for f in files:
        os.remove(f)
    return {"file": os.path.basename(pdf), "pagine": n, "esito": "OK" if not bloccanti else "DA_CORREGGERE",
            "bloccanti": bloccanti, "volti_da_guardare": [p["pagina"] for p in da_guardare]}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf", nargs="+")
    ap.add_argument("--json")
    ap.add_argument("--foglio")
    a = ap.parse_args()
    ris = [controlla(p, a.foglio) for p in a.pdf]
    for r in ris:
        tipi = sorted({e.split(":")[0] for p in r["bloccanti"] for e in p["errori"]})
        print(f'{r["esito"]:14} {r["file"]}  pagine {r["pagine"]}  bloccanti {len(r["bloccanti"])} {tipi}  volti da guardare {r["volti_da_guardare"][:10]}')
    if a.json:
        json.dump(ris, open(a.json, "w"), ensure_ascii=False, indent=1)
    sys.exit(0 if all(r["esito"] == "OK" for r in ris) else 1)
