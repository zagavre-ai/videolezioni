#!/usr/bin/env python3
"""Impagina la dispensa A4 di una Parte di videolezione, dal video finale.

Uso:
  python3 dispensa.py --video V.mp4 --timeline timeline_Parte1.json \
      --materia "Economia e marketing delle aziende della moda" --titolo "Prodotto" \
      --out Economia_Prodotto_Parte1_dispensa.pdf [--mappe-out ..._MAPPE.pdf] [--lavoro DIR]

Una schermata per pagina, tutta larghezza (277x156 mm su A4 orizzontale), piè di pagina con
materia e «Pagina N», testo invisibile (OCR) sopra ogni schermata, indice cliccabile e segnalibri.
Nessun nome del docente, nessun numero di lezione.
"""
import difflib
import argparse, io, json, os, re, subprocess, sys, glob
import numpy as np
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

A4W, A4H = 297 * mm, 210 * mm
MARG = 10 * mm
SW = A4W - 2 * MARG          # larghezza schermata
CROP_BASSO = 60              # px tolti in basso: il piè di pagina del video, sostituito dal nostro
SH = SW * (1080 - CROP_BASSO) / 1920   # altezza schermata
JPG_Q = 90
JPG_W = 1920                 # risoluzione del video: non si ingrandisce (sarebbe solo più sfocato)
BLU, BLU_NOTTE = (0x20/255, 0x60/255, 0xAF/255), (0x0B/255, 0x15/255, 0x30/255)

SALTA = {"SIGLAFIN", "COMPITI_INTRO", "QV", "COVER", "D0"}
ALIAS = {"MAPF": "MAPFIN", "COMP": "COMPITI", "GL": "GLOSS", "RF": "RIPFIN", "SIGLAF": "SIGLAFIN", "CI": "COMPITI_INTRO", "VE": "QV"}   # QV = verifica finale: i quiz non vanno in dispensa
NOMI = {"T": "Titolo", "D": "Lezione", "A": "Approfondimento", "M": "Mappa", "R": "Ripasso", "Q": "Quiz"}
EPS_CAMBIO = 5.0     # differenza media (0-255) sulla fascia del titolo = cambio di slide
FONT_DIR_CAND = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
_CAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "caratteri")

from functools import lru_cache


@lru_cache(maxsize=24)
def apri(path):
    """Fotogramma di analisi (1 fps). Può essere estratto ridotto (960x540, più veloce): si riporta a 1920x1080
    perché tutte le misure sono in pixel a 1920. Le pagine della dispensa NON usano questi fotogrammi
    (si estraggono a piena risoluzione dal video, solo quelli scelti)."""
    im = Image.open(path)
    im.load()
    return im if im.width == 1920 else im.convert("RGB").resize((1920, 1080), Image.BILINEAR)

def _reg(nome, file, riserva):
    try:
        pdfmetrics.registerFont(TTFont(nome, os.path.join(_CAR, file))); return nome
    except Exception:
        return riserva
FONT_TITOLI = _reg("Bricolage800", "BricolageGrotesque-ExtraBold.ttf", "Helvetica-Bold")
FR = _reg("Figtree", "Figtree-Regular.ttf", "Helvetica")
FB = _reg("FigtreeBold", "Figtree-Bold.ttf", "Helvetica-Bold")


def sh(cmd):
    return subprocess.run(cmd, check=True, capture_output=True)


def estrai_1fps(video, d):
    os.makedirs(d, exist_ok=True)
    if not glob.glob(d + "/*.jpg"):
        sh(["ffmpeg", "-v", "error", "-i", video, "-vf", "fps=1,scale=1920:1080", "-q:v", "2", d + "/%05d.jpg"])
    return sorted(glob.glob(d + "/*.jpg"))


def banda_titolo(path):
    # fascia alta della schermata (titolo), senza il tondo del docente: serve a vedere i cambi di slide
    im = apri(path).convert("L").crop((0, 30, 1400, 190)).resize((140, 16))
    return np.asarray(im, dtype=np.float32)


def tipo(k):
    return k.rstrip("0123456789")


def trova_copertina(fs):
    """Timeline senza chiave COPERTINA: la prima schermata dopo la sigla con «VIDEOLEZIONE» (OCR)."""
    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR()
    for t in range(10, min(80, len(fs) - 1), 2):
        res, _ = ocr(np.asarray(apri(fs[t]).convert("RGB")))
        if res and any(("VIDEOLEZIONE" in x[1].upper().replace(" ", "") or "INTRODUZIONE" in x[1].upper().replace(" ", "")) for x in res):
            return t + 1.0
    return 20.0


def scheda_titolo(fs, i0, i1):
    """La scheda di titolo (blu scuro) tra i0 e i1: il secondo più scuro e fermo."""
    n = len(fs)
    def g(i):
        return np.asarray(apri(fs[min(max(i, 0), n - 1)]).convert("L").resize((96, 54)), dtype=np.float32)
    cand = []
    for i in range(i0, i1 + 1):
        m = float(g(i).mean())
        mov = float(np.abs(g(i) - g(i - 1)).mean() + np.abs(g(i) - g(i + 1)).mean())
        cand.append((m + 6 * mov, i))
    return min(cand)[1]


def stabile(fs, i0, i1):
    """Il secondo più fermo tra i0 e i1 (fuori dalle dissolvenze)."""
    n = len(fs)
    def g(i):
        return np.asarray(apri(fs[min(max(i, 0), n - 1)]).convert("L").resize((96, 54)), dtype=np.float32)
    best, bs = i0, 1e9
    for i in range(i0, i1 + 1):
        sc = float(np.abs(g(i) - g(i - 1)).mean() + np.abs(g(i) - g(i + 1)).mean())
        if sc < bs:
            best, bs = i, sc
    return best


def trova_crop(fs, ocr=None):
    """Altezza (px su 1080) a cui tagliare per togliere il piè di pagina del video («Pagina N»):
    si cerca, in basso, l'ultimo gruppo di righe con scritte."""
    tops = []
    for fr in (0.15, 0.3, 0.45, 0.6, 0.75, 0.9):
        a = np.asarray(apri(fs[int(len(fs) * fr)]).convert("L")).astype(int)
        diff = (np.abs(a[900:, :] - a[900:, 5:6]) > 10).sum(1)
        righe = np.where(diff > 15)[0]
        if len(righe) == 0:
            continue
        top = righe[-1]
        for y in righe[::-1][1:]:
            if top - y > 12:
                break
            top = y
        tops.append(900 + int(top))
    if not tops:
        return 1020
    return int(np.median(tops)) - 26


def normalizza_timeline(tl, n):
    """Accetta [chiave, inizio, durata] (Caputi) oppure [chiave, inizio, etichetta] (Mazzotti: la
    durata è fino al segmento dopo). Ritorna [(chiave, inizio, durata)]."""
    ris = []
    for q, e in enumerate(tl):
        k, st, x = e[0], float(e[1]), e[2] if len(e) > 2 else None
        if k.rstrip("0123456789") == "BR":      # stacchi di 1 s tra una scheda e l'altra: mai in dispensa
            continue
        k = ALIAS.get(k.rstrip("0123456789"), k) if k.rstrip("0123456789") in ALIAS else k
        if isinstance(x, (int, float)):
            dur = float(x)
        else:
            fine = float(tl[q + 1][1]) if q + 1 < len(tl) else float(n)
            dur = fine - st
        ris.append((k, st, dur))
    return ris


def contenuto(path):
    """Maschera piccola del contenuto (non sfondo) della parte sinistra, per vedere se sparisce roba."""
    im = np.asarray(apri(path).convert("L").crop((0, 200, COL_X, 960)).resize((284, 152)), dtype=np.float32)
    bg = float(np.median(im))
    return np.abs(im - bg) > 25


def nitido(fs, tt, start):
    """Tra gli ultimi 4 fotogrammi di una schermata scarta quelli in dissolvenza (contrasto più basso)."""
    js = list(range(max(int(start), int(tt) - 3), int(tt) + 1))
    if len(js) < 2:
        return tt
    sd = {}
    for j in js:
        sd[j] = float(np.asarray(apri(fs[j]).convert("L").crop((0, 200, COL_X, 1040)).resize((192, 112)), dtype=np.float32).std())
    mx = max(sd.values())
    buoni = [j for j in js if sd[j] >= 0.93 * mx]
    return max(buoni)


def _parole(r):
    """Le righe OCR di una mappa senza legenda e intestazione (per riconoscere la stessa mappa)."""
    out = {re.sub(r"\W", "", x[1].lower()) for x in r} - {""}
    return {w for w in out if not any(l in w for l in ("concettocentrale", "dateesequenze", "parolechiave",
            "esempieopere", "conseguenze", "mappadel", "mappaconcettuale", "legenda", "centrostudi", "telesio"))}


def mappa_intera(fs, a, z):
    """Tra gli ultimi secondi della mappa: la più completa (più riquadri pastello) e, a parità, quella con
    meno giallo (nessun riquadro acceso). Scarta i fotogrammi in dissolvenza (poco bianco)."""
    best, bk = max(a, z - 2), None
    for i in range(max(a, z - 8), max(a + 1, z)):
        x = np.asarray(apri(fs[i]).convert("RGB").resize((320, 180)), dtype=np.int16)
        mx, mn = x.max(2), x.min(2)
        bianco = (mn > 235).mean()
        if bianco < 0.25:
            continue
        gi = ((x[..., 0] > 200) & (x[..., 1] > 180) & (x[..., 2] < 110)).mean()
        pa = ((mx - mn > 18) & (mn > 150)).mean()
        key = (round(pa, 2), -gi, i)
        if bk is None or key > bk:
            best, bk = i, key
    return best


def fermo(fs, t):
    """Il fotogramma non è in mezzo a una dissolvenza: uguale (a sinistra del docente) al secondo prima o dopo."""
    i = int(t)
    def g(j):
        j = min(max(j, 0), len(fs) - 1)
        return np.asarray(apri(fs[j]).convert("L").crop((0, 0, 1400, 960)).resize((140, 96)), dtype=np.float32)
    a = g(i)
    return min(float(np.abs(a - g(i - 1)).mean()), float(np.abs(a - g(i + 1)).mean())) < 2.5


def mappa_migliore(fs, t):
    """M2: tra i fotogrammi 1 fps vicini a t con la stessa domanda in alto (la stessa mappa), quello con più
    riquadri pastello e meno giallo acceso; scarta le dissolvenze. None se non trova nulla."""
    def car(i):
        x = np.asarray(Image.open(fs[i]).convert("RGB").resize((320, 180)), dtype=np.int16)
        mx, mn = x.max(2), x.min(2)
        return x, (mn > 235).mean(), ((x[..., 0] > 230) & (x[..., 1] > 200) & (x[..., 2] < 70)).mean(), \
            ((mx - mn > 18) & (mn > 150)).mean()
    n = len(fs); c = min(max(int(round(t)), 0), n - 1)
    ref = car(c)[0][3:24, :215].astype(np.float32)
    cand = []
    for verso in (-1, 1):
        fuori = 0
        i = c
        while 0 <= i < n and abs(i - c) <= 40:
            x, bianco, gi, pa = car(i)
            stessa = (np.abs(x[3:24, :215] - ref).max(2) > 60).mean() < 0.004   # M2: la stessa domanda
            if not stessa or bianco < 0.25:
                fuori += 1
                if fuori >= 2:
                    break
            else:
                fuori = 0
                cand.append((pa, gi, i))
            i += verso
    if not cand:
        return None
    mx = max(c_[0] for c_ in cand)
    buoni = [c_ for c_ in cand if c_[0] >= 0.97 * mx]
    return min(buoni, key=lambda c_: (round(c_[1], 3), -c_[2]))[2]


def mappa_da_dissolvenza(best, fade):
    """M2: se nella mappa intera resta un riquadro acceso in giallo fino alla dissolvenza, il fotogramma della
    dissolvenza ha già il colore vero del riquadro: si riporta alla luminosità piena (per ogni canale
    fade = A*best + B, stimati fuori dal giallo) e lo si usa. None se non torna."""
    b = np.asarray(best.convert("RGB")).astype(np.float32); f = np.asarray(fade.convert("RGB")).astype(np.float32)
    gi = (b[..., 0] > 230) & (b[..., 1] > 200) & (b[..., 2] < 70)      # riempimento giallo pieno
    if gi.mean() < 0.002:
        return None
    from scipy.ndimage import binary_dilation
    fuori = ~binary_dilation(gi, iterations=12)
    out = np.zeros_like(f)
    for ch in range(3):
        x, y = b[..., ch][fuori][::7], f[..., ch][fuori][::7]
        A, B = np.polyfit(x, y, 1)
        if not (0.3 < A < 0.97):
            return None
        out[..., ch] = (f[..., ch] - B) / A
        res = np.abs(A * x + B - y).mean()
        if res > 6:
            return None
    out = np.clip(out, 0, 255)
    if ((out[..., 0] > 230) & (out[..., 1] > 200) & (out[..., 2] < 70)).mean() > 0.2 * gi.mean():
        return None      # il giallo c'è ancora: non è la mappa spenta
    return Image.fromarray(out.astype(np.uint8))


def copertina_sintetica(materia, titolo, logo_da):
    """M2: Parte senza copertina nel video (le Parti 2 e 3 cominciano con lo spiegone): copertina con la stessa
    grafica di quella delle slide (logo, «MATERIA · VIDEOLEZIONE», titolo, trattino blu), senza argomenti."""
    from PIL import ImageDraw, ImageFont
    im = Image.new("RGB", (1920, 1080), (255, 255, 255))
    if logo_da is not None:
        lg = np.asarray(logo_da.convert("RGB").resize((1920, 1080)))[0:135, 0:700].copy()
        # solo il logo: tutto ciò che è a destra dell'ultimo pixel scuro del logo resta bianco
        im.paste(Image.fromarray(lg), (0, 0))
    d = ImageDraw.Draw(im)
    fb = ImageFont.truetype(os.path.join(_CAR, "Figtree-Bold.ttf"), 26)
    ft = ImageFont.truetype(os.path.join(_CAR, "BricolageGrotesque-ExtraBold.ttf"), 88)
    lab = (materia.upper() + "  ·  VIDEOLEZIONE")
    x = 80
    for ch in lab:
        d.text((x, 245), ch, font=fb, fill=(32, 96, 175)); x += d.textlength(ch, font=fb) + 3
    tt = titolo if materia.lower().startswith("storia v") else titolo.upper()
    righe, cur = [], ""
    for w in tt.split():
        prova = (cur + " " + w).strip()
        if d.textlength(prova, font=ft) > 1240 and cur:
            righe.append(cur); cur = w
        else:
            cur = prova
    righe.append(cur)
    y = 300
    for r in righe:
        d.text((80, y), r, font=ft, fill=(11, 21, 48)); y += 104
    d.rectangle((80, y + 30, 160, y + 36), fill=(32, 96, 175))
    return im


def difetto(im):
    """Stessi criteri del controllo duro: pagina vuota o presa in dissolvenza (sbiadita)."""
    s = np.asarray(im.convert("RGB").resize((480, 255)), dtype=np.int16)
    lum = s.mean(axis=2)
    if lum.std() < 6:
        return "vuota"
    f = np.asarray(im.convert("RGB"), dtype=np.int16)
    if f.shape[1] == 1920:
        bz = f[475:575, 1450:1820]
        gial = (bz[..., 0] > 185) & (bz[..., 1] > 160) & (bz[..., 2] < 200) & (bz[..., 0] - bz[..., 2] > 60)
        if gial.mean() > 0.6:
            return "docente (dissolvenza)"
    sat = (s.max(axis=2) - s.min(axis=2)).mean()
    if 95 < lum.mean() < 228 and (lum > 235).mean() < 0.35 and sat < 14:     # un po' più severo del controllo
        return "sbiadita"
    if lum.mean() < 100 and np.percentile(lum, 99.9) < 140:     # M2: dissolvenza su scheda scura
        return "sbiadita"
    return None


def fermo_prima(fs, t, soglia=2.0):
    """Fotogramma stabile: uguale (a sinistra del docente) a quello di un secondo prima. Così non si prende mai
    l'inizio di una dissolvenza né un'animazione a metà."""
    i = int(t)
    def g(j):
        j = min(max(j, 0), len(fs) - 1)
        return np.asarray(apri(fs[j]).convert("L").crop((0, 0, 1400, 960)).resize((140, 96)), dtype=np.float32)
    return float(np.abs(g(i) - g(i - 1)).mean()) < soglia


def _piccolo(fs, i):
    x = apri(fs[min(max(i, 0), len(fs) - 1)])
    return np.asarray(x.convert("RGB").resize((320, 180)), dtype=np.int16)


def simile_mappa(x):
    """x: fotogramma 320x180. Mappa del docente: fondo bianco, riquadri pastello, niente fascia del docente."""
    mx, mn = x.max(2), x.min(2)
    bianco = (mn > 235).mean()
    gi = (x[..., 0] > 200) & (x[..., 1] > 175) & (x[..., 2] < 120)
    pastello = ((mx - mn > 18) & (mn > 150) & ~gi).mean()
    fascia = gi[80:100, 240:310].mean()
    return bianco > 0.3 and pastello > 0.04 and fascia < 0.3


LEGENDA_M = ("concettocentrale", "dateesequenze", "esempieopere", "legenda", "parolechiave", "conseguenze")


def trova_mappe(fs, ocr, video, lavoro):
    """Tutte le mappe del video, indipendentemente dalla timeline: si cercano i tratti di video «mappa» e, in
    ciascuno, i momenti fermi (almeno 2 s); di ogni mappa resta la versione più completa (le tappe della
    costruzione ramo per ramo sono contenute in quella finale). Ritorna [(tempo, immagine, righe_ocr)]."""
    n = len(fs)
    cand = []
    prev = None; fermo_da = None
    piccoli = {}
    for i in range(n):
        x = _piccolo(fs, i)
        m = simile_mappa(x)
        g = x.mean(2).astype(np.float32)
        if m and prev is not None and float(np.abs(g - prev).mean()) < 1.2:
            fermo_da = i - 1 if fermo_da is None else fermo_da
        else:
            if fermo_da is not None and i - 1 - fermo_da >= 1:
                cand.append(max(fermo_da, i - 2))      # un secondo prima della fine del tratto fermo (mai la dissolvenza)
            fermo_da = None
        prev = g if m else None
    if fermo_da is not None:
        cand.append(max(fermo_da, n - 2))
    mappe = []
    for i in cand:
        raw = frame_alta(video, i + 0.5, "%s/hi/mappa%05d.png" % (lavoro, i))
        im = togli_piede(raw)
        rr = ocr_pagina(ocr, im)
        tx = re.sub(r"\s+", "", " ".join(x[1] for x in rr).lower())
        if not any(l in tx for l in LEGENDA_M):
            continue
        w = _parole(rr)
        if len(w) < 3:
            continue
        gi = np.asarray(im.convert("RGB").resize((320, 180)), dtype=np.int16)
        giallo = ((gi[..., 0] > 230) & (gi[..., 1] > 200) & (gi[..., 2] < 70)).mean()
        mappe.append([i, im, rr, w, giallo])
    # la stessa mappa: resta la più completa; a parità, quella senza riquadro acceso (giallo) e più tarda
    tieni = []
    for q, m in enumerate(mappe):
        dom = False
        for r, o in enumerate(mappe):
            if r == q:
                continue
            comune = len(m[3] & o[3])
            if comune >= 0.8 * len(m[3]):
                if len(o[3]) > len(m[3]):
                    dom = True; break
                if abs(len(o[3]) - len(m[3])) <= 1 and comune >= 0.8 * len(o[3]):
                    if (round(o[4], 3), -o[0]) < (round(m[4], 3), -m[0]):
                        dom = True; break
        if not dom:
            tieni.append(m)
    print("   mappe trovate nel video:", [m[0] for m in tieni], "(candidati %d)" % len(mappe))
    return [(m[0], m[1], m[2]) for m in tieni]


def mappa_grande(im):
    """La mappa a tutta pagina, senza deformare: l'intestazione (domanda + legenda, sopra la linea sottile) resta
    in alto; il corpo della mappa si ritaglia ai suoi bordi e si ingrandisce fino a riempire il resto della pagina."""
    a = np.asarray(im.convert("RGB")).astype(np.int16)
    nb = a.min(2) < 236
    grig0 = (np.abs(a[..., 0] - a[..., 2]) < 20) & (a.min(2) > 150) & (a.min(2) < 240)
    lunghe = grig0.sum(1) > 0.6 * nb.shape[1]      # linee sottili grigie di separazione (non i riquadri della mappa)
    basso = [y for y in np.where(lunghe)[0] if y > 940]
    fondo = min(basso) - 2 if basso else 1075       # sopra la linea del piè di pagina
    nb[fondo:] = False
    # la linea sottile dell'intestazione: la prima riga lunga e grigia chiara sotto la domanda (non una freccia della mappa)
    grig = (np.abs(a[..., 0] - a[..., 2]) < 20) & (a.min(2) > 150) & (a.min(2) < 240)
    sep = [y for y in np.where(lunghe)[0] if 60 < y < 300 and grig[y].sum() > 0.5 * nb.shape[1]]
    hdr = (min(sep) + 6) if sep else 0
    nb[lunghe] = False
    corpo = nb.copy(); corpo[:hdr] = False
    righe = np.where(corpo.sum(1) > 3)[0]; col = np.where(corpo.sum(0) > 3)[0]
    if len(righe) == 0 or len(col) == 0:
        return im
    y0, y1 = max(hdr, righe[0] - 20), min(fondo, righe[-1] + 20)
    x0, x1 = max(0, col[0] - 20), min(1920, col[-1] + 20)
    cr = im.crop((x0, y0, x1, y1))
    alto = 1080 - hdr - 30
    sc = min(1860 / cr.width, alto / cr.height)
    if sc <= 1.08:
        return im
    cr = cr.resize((int(cr.width * sc), int(cr.height * sc)), Image.LANCZOS)
    out = Image.new("RGB", (1920, 1080), (255, 255, 255))
    if hdr:
        out.paste(im.crop((0, 0, 1920, hdr)), (0, 0))
    out.paste(cr, ((1920 - cr.width) // 2, hdr + 10 + (alto - cr.height) // 2))
    return out


def riga_intestazione(im):
    """y della linea sottile grigia sotto la domanda della mappa (0 se non c'è)."""
    a = np.asarray(im.convert("RGB")).astype(np.int16)
    grig = (np.abs(a[..., 0] - a[..., 2]) < 20) & (a.min(2) > 150) & (a.min(2) < 240)
    sep = [y for y in np.where(grig.sum(1) > 0.6 * a.shape[1])[0] if 60 < y < 300]
    return min(sep) if sep else 0


TITOLO_LEZ = ""


def concetto_e_ramo(righe, im, lim):
    """Mappa senza domanda: concetto centrale (riquadro pesca più grande) + il ramo più vicino («Umberto Saba · Vita»)."""
    from scipy import ndimage
    a = np.asarray(im.convert("RGB")).astype(np.int16)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    pesca = (r > 220) & (r - g > 22) & (g - b < 32) & (b > 150) & (g > 170)      # pesca (non paglierino: g-b alto)
    pesca[:lim + 5] = False
    lab, n = ndimage.label(pesca)
    if not n:
        return ""
    k = int(np.argmax(ndimage.sum(pesca, lab, range(1, n + 1)))) + 1
    sl = ndimage.find_objects(lab)[k - 1]
    y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
    cy, cx = (y0 + y1) / 2, (x0 + x1) / 2
    dentro, fuori = [], []
    for x in righe:
        try:
            xs = [p[0] for p in x[0]]; ys = [p[1] for p in x[0]]
        except Exception:
            continue
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        t = x[1].strip()
        tn = re.sub(r"\W", "", t.lower())
        if my < lim or len(tn) < 3 or any(l in tn for l in LEGENDA_M) or re.search(r"\d+\s*di\s*\d+", t.lower()):
            continue
        if x0 <= mx <= x1 and y0 <= my <= y1:
            dentro.append((my, t))
        else:
            fuori.append(((mx - cx) ** 2 + (my - cy) ** 2, t))
    if not dentro:
        return ""
    dentro.sort()
    conc = " ".join(t for _, t in dentro[:2]) if len(dentro) > 1 and len(dentro[0][1]) < 14 else dentro[0][1]
    if TITOLO_LEZ and re.sub(r"\W", "", TITOLO_LEZ.lower()) in re.sub(r"\W", "", conc.lower()):
        conc = TITOLO_LEZ
    if TITOLO_LEZ and re.sub(r"\W", "", conc.lower()) == re.sub(r"\W", "", TITOLO_LEZ.lower()):
        conc = TITOLO_LEZ            # l'OCR perde gli spazi delle maiuscole: si usa il titolo scritto bene
    conc = conc if not conc.isupper() else conc.title()
    if fuori:
        ramo = min(fuori)[1]
        ramo = ramo if not ramo.isupper() else ramo.capitalize()
        return ("%s · %s" % (conc, ramo[:1].upper() + ramo[1:]))[:80]
    return conc


def titolo_mappa(righe, im=None):
    """Titolo della mappa: la domanda in alto (righe nella fascia alta, senza legenda e intestazione)."""
    alte = []
    lim = (riga_intestazione(im) or 200) if im is not None else 200
    for x in righe:
        try:
            y = min(p[1] for p in x[0])
        except Exception:
            continue
        t = x[1].strip()
        tn = re.sub(r"\W", "", t.lower())
        if tn == "mappa" or min(p[0] for p in x[0]) > 1350:      # la legenda sta a destra
            continue
        if re.search(r"mappa\W*\d+\s*di\s*\d+|^\W*\d+\s*di\s*\d+\W*$", t.lower()):     # «Mappa 1 di 2»: non è il titolo
            continue
        if y < lim and min(p[0] for p in x[0]) < 220 and len(tn) > 3 and not any(l in tn for l in LEGENDA_M + ("mappadel", "mappaconcettuale", "centrostudi", "telesio")):
            alte.append((y, min(p[0] for p in x[0]), t))
    alte.sort()
    tt = " ".join(t for _, _, t in alte)[:90]
    if not tt.strip() and im is not None:
        tt = concetto_e_ramo(righe, im, lim)
    tt = re.sub(r"\b([Cc])os'e\s*", r"\1os'è ", tt).replace("perche ", "perché ").replace("Perche ", "Perché ")
    return tt.strip() or "Mappa della lezione"


def maschera_immagini(a):
    """Dove ci sono dipinti, foto, disegni: componenti grandi con molti colori diversi (le card e il testo ne
    hanno pochi). Lì la normalizzazione delle card non deve toccare niente."""
    from scipy import ndimage
    H, W, _ = a.shape
    bg = np.median(a[::8, ::8].reshape(-1, 3), axis=0)
    diff = np.abs(a - bg).max(2) > 25
    diff = ndimage.binary_closing(diff[::2, ::2], np.ones((5, 5), bool))
    lab, nl = ndimage.label(diff)
    mask = np.zeros((H, W), bool)
    q = (a[::2, ::2] // 16).astype(np.int32)
    codice = q[..., 0] * 256 + q[..., 1] * 16 + q[..., 2]
    for i_, sl in enumerate(ndimage.find_objects(lab), 1):
        if sl is None:
            continue
        h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
        if h < 40 or w < 40:
            continue
        comp = lab[sl] == i_
        cod = codice[sl][comp]
        if len(cod) < 1500:
            continue
        vals, cnt = np.unique(cod, return_counts=True)
        ricchi = (cnt > max(8, 0.0005 * len(cod))).sum()
        if ricchi > 90:
            m2 = np.zeros(diff.shape, bool); m2[sl] = comp
            m2 = ndimage.binary_dilation(m2, iterations=3)
            mask |= np.kron(m2, np.ones((2, 2), bool))[:H, :W]
    return mask


def card_uguali_sicura(im):
    """card_uguali, ma dipinti e foto restano identici all'originale."""
    a0 = np.asarray(im.convert("RGB")).astype(np.float32)
    m = maschera_immagini(a0)
    out = np.asarray(card_uguali(im).convert("RGB")).astype(np.float32)
    if float(np.median(a0[::8, ::8].mean(2))) > 150:
        # testo azzurrino attenuato (righe non ancora lette di tabelle e glossari): blu pieno come le righe lette
        lum_ = out.mean(2)
        az = (out[..., 2] - out[..., 0] > 25) & (lum_ > 150) & (lum_ < 215) & ~m
        az[:200] = False
        tt_ = np.clip((255 - lum_) / (255 - 195), 0, 1)
        for ch, v in enumerate((32, 96, 175)):
            out[..., ch] = np.where(az, 255 - (255 - v) * tt_, out[..., ch])
        # fondo giallino della card accesa (slide chiare): come le altre card
        r_, g_, b_ = out[..., 0], out[..., 1], out[..., 2]
        gialline = (r_ > 238) & (g_ > 232) & (b_ > 185) & (r_ - b_ > 10) & ~m
        gialline[:150] = False
        out[gialline] = (247, 248, 251)
    if m.any():
        out[m] = a0[m]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def zoom_libro(im, righe):
    """Pagina di libro fotografata con testo minuto: ritaglio ingrandito a tutta pagina (None se non serve)."""
    piccole = []
    for x in righe:
        try:
            xs = [p[0] for p in x[0]]; ys = [p[1] for p in x[0]]
        except Exception:
            continue
        h = max(ys) - min(ys)
        if 6 <= h <= 22 and max(xs) < 1420 and min(ys) > 150 and len(x[1].strip()) > 8:
            piccole.append((min(xs), min(ys), max(xs), max(ys)))
    if len(piccole) < 10:
        return None
    x0 = max(0, min(p[0] for p in piccole) - 30); y0 = max(0, min(p[1] for p in piccole) - 30)
    x1 = min(1920, max(p[2] for p in piccole) + 30); y1 = min(1080, max(p[3] for p in piccole) + 30)
    if (x1 - x0) * (y1 - y0) < 0.12 * 1920 * 1080:
        return None
    cr = im.crop((x0, y0, x1, y1))
    sc = min(1840 / cr.width, 1000 / cr.height)
    if sc < 1.25:
        return None
    cr = cr.resize((int(cr.width * sc), int(cr.height * sc)), Image.LANCZOS)
    out = Image.new("RGB", (1920, 1080), (255, 255, 255))
    out.paste(cr, ((1920 - cr.width) // 2, (1080 - cr.height) // 2))
    return out


FINE_PEZZO = {}


def scegli(tl, fs, copertina=None):
    """Ritorna lista di (tempo_s, tipo, chiave) delle schermate da mettere in dispensa."""
    n = len(fs)
    tl = normalizza_timeline(tl, n)
    ban, con = {}, {}
    def b(i):
        if i not in ban:
            ban[i] = banda_titolo(fs[i])
        return ban[i]
    def c(i):
        if i not in con:
            con[i] = contenuto(fs[i])
        return con[i]
    grg = {}
    def gg(i):
        if i not in grg:
            grg[i] = np.asarray(apri(fs[i]).convert("L").crop((0, 150, 1400, 980)).resize((140, 83)), dtype=np.float32)
        return grg[i]
    def cambio_slide(i):
        if float(np.abs(b(i) - b(i - 1)).mean()) > EPS_CAMBIO:
            return True
        if float(np.abs(gg(i) - gg(i - 1)).mean()) > 9:     # cambiano le immagini allo stesso posto
            return True
        MINORE.add(i)
        p = c(i - 1); tot = p.sum(); q = c(i)
        if tot > 240 and (p & ~q).sum() / tot > 0.3:     # il contenuto di prima è sparito
            MINORE.discard(i)
            return True
        # una sola card cambia (es. sotto un'immagine): si guarda zona per zona (griglia 4x4)
        for ys in range(0, 152, 38):
            for xs in range(0, 284, 71):
                pc = p[ys:ys + 38, xs:xs + 71]; n_ = pc.sum()
                if n_ > 120 and (pc & ~q[ys:ys + 38, xs:xs + 71]).sum() / n_ > 0.45:
                    return True
        return False
    MINORE = set()      # cambi piccoli (una zona): se la schermata è durata poco non si ricomincia da lì
    scelte = []
    ha_cop = any(k == "COPERTINA" for k, _, _ in tl)
    for k, s, dur in tl:
        if k in SALTA:
            continue
        t = tipo(k)
        a, z = int(s), min(int(s + dur), n - 1)
        da = a
        if k == "COPERTINA":
            scelte.append((s + 1.5, "C", k))    # tempo esatto (non arrotondato): la copertina scelta dalla timeline    # copertina: prima che compaia l'elenco degli argomenti
            continue
        if k == "SIGLA" and ha_cop:
            continue
        if not ha_cop and (k in ("SIG", "SIGLA") or a == 0):   # primo pezzo: sigla, copertina, introduzione
            if copertina is None:
                continue
            scelte.append((copertina, "C", "COPERTINA"))
            da = int(copertina) + 4
            t = "D"
        elif t == "T":
            if dur <= 8:
                scelte.append((a + max(1.0, min(dur - 1.3, 4.0)), "T", k))
                continue
            scelte.append((None, "TI", k))     # scheda di titolo in dissolvenza: l'argomento si segna sulla prima pagina
            da = a + 4
            t = "D"
        if t == "Q":      # i quiz non si inseriscono (Sara, 28/12); se dopo la scheda c'è altro (mappe…) si scansiona
            if dur <= 8:
                continue
            da = a + 4
            t = "D"
        if k.startswith("MAPFIN") or t == "M":   # mappa: l'immagine intera (fine del pezzo, senza evidenziazione)
            scelte.append((mappa_intera(fs, a, z), "M", k)); continue
        FINE_PEZZO[k] = z
        if k == "COMPITI":      # compiti: uno alla volta, nessuno si perde: un fotogramma ogni 3 s
            for i in range(da + 2, z, 3):
                scelte.append((float(i), "COMPITI", k))
            continue
        # una schermata per slide (l'ultima prima del cambio)
        start = da
        for i in range(da + 1, z + 1):
            cambio = i == z or cambio_slide(i)
            if cambio:
                fine = i - 1 if i < z else z - 1
                tt = min(fine, i - 2 if i < z else z - 3)   # 1-3 s prima, fuori dalla dissolvenza
                if tt - start >= 3:
                    scelte.append((nitido(fs, max(tt, start), start), t if k not in ("GLOSS", "RIPFIN", "COMPITI", "QV") else k, k))
                    start = i
                elif i == z and not any(x[2] == k and x[0] is not None and x[0] >= start for x in scelte):
                    scelte.append((max(start, z - 3), t, k))
                elif i not in MINORE:
                    start = i if i < z else start
    # M2: approfondimenti animati: di ogni scheda anche la schermata FINALE (costruzione completa), l'ultimo
    # fotogramma fermo (o non in dissolvenza) prima che cambi l'intestazione
    def _g(i):
        return np.asarray(apri(fs[min(max(i, 0), n - 1)]).convert("L").resize((240, 135)), dtype=np.float32)
    def _testa(g):
        return g[15:36, 5:172]
    nuove = []
    for t, ty, k in scelte:
        if ty != "A" or t is None or k not in FINE_PEZZO:
            nuove.append((t, ty, k)); continue
        t0 = int(t); z = min(FINE_PEZZO[k], n - 1)
        g0 = _g(t0); h0 = _testa(g0)
        e = t0
        while e + 1 < z and np.abs(_testa(_g(e + 1)) - h0).mean() < 6:
            e += 1
        best = None
        for j in range(e, max(t0, e - 5) - 1, -1):
            gj, gp = _g(j), _g(j - 1)
            if np.abs(gj - gp).mean() < 1.5 and gj[20:125, :172].std() > 0.9 * g0[20:125, :172].std():
                best = j; break
        if best is None and e > t0:
            # animazione che non si ferma mai: l'ultimo fotogramma con la stessa intestazione, se non è in dissolvenza
            se, sp = _g(e)[20:125, :172].std(), _g(e - 1)[20:125, :172].std()
            best = e if se >= 0.93 * sp else e - 1
        if best is None or best <= t0:
            nuove.append((t, ty, k)); continue
        # si aggiunge la schermata finale; quella a metà la toglie poi `main` se il suo testo è già nella finale
        # (card già viste / slide ancora vuota), altrimenti resta (card che scorrono)
        nuove.append((t, ty, k))
        nuove.append((float(best) - 0.6, ty, k))     # 0,6 s prima: il fotogramma 1 fps è a metà secondo
    scelte = nuove
    # scarta doppioni quasi identici (si confronta solo la parte sinistra: il docente si muove)
    ris, prev = [], None
    for t, ty, k in scelte:
        if ty == "TI":
            ris.append((None, ty, k)); continue
        t = max(0, min(n - 1, t))
        if ty in ("COMPITI", "C"):     # la copertina del video non entra (si disegna): non fa da confronto
            ris.append((t, ty, k)); continue
        im = np.asarray(apri(fs[int(t)]).convert("L").crop((0, 0, 1400, 1040)).resize((96, 54)), dtype=np.float32)
        if prev is not None and float(np.abs(im - prev).mean()) < 1.0:
            continue
        ris.append((t, ty, k)); prev = im
    return ris


COL_X = 1415   # la colonna destra (docente, fascia, parole chiave) comincia dopo questa x


def riquadro_docente(im):
    """Riquadro 4:3 del prof. Mazzotti (412x309 a x=1428, y=148) + fascia gialla piena col nome sotto
    (x≈1428-1848, y≈460-592) + ombra. Si riconosce dalla fascia gialla PIENA in quella posizione
    (le card evidenziate e i riquadri delle mappe hanno solo il bordo giallo: non contano).
    Ritorna (x0, y0, x1, y1) da cancellare, oppure None."""
    a = np.asarray(im.convert("RGB")).astype(np.int16)
    zona = a[300:760, 1380:]
    gi = (zona[..., 0] > 200) & (zona[..., 1] > 175) & (zona[..., 2] < 120)
    if gi.sum() < 15000:
        return None
    from scipy import ndimage      # solo il blocco giallo più grande (non i bordi delle card accese lì vicino)
    lab, nl = ndimage.label(gi)
    if nl > 1:
        dim = ndimage.sum(gi, lab, range(1, nl + 1))
        gi = lab == (int(np.argmax(dim)) + 1)
        if gi.sum() < 15000:
            return None
    ys, xs = np.where(gi)
    x0, x1 = int(np.percentile(xs, 1)) + 1380, int(np.percentile(xs, 99)) + 1380
    y0, y1 = int(np.percentile(ys, 1)) + 300, int(np.percentile(ys, 99)) + 300
    if not (1395 <= x0 <= 1530 and 1780 <= x1 <= 1900 and 60 <= y1 - y0 <= 220):
        return None
    pieno = gi[y0 - 300:y1 - 300 + 1, x0 - 1380:x1 - 1380 + 1].mean()
    if pieno < 0.45:
        return None
    # a sinistra si parte poco prima del riquadro (in alcune lezioni le card arrivano fin quasi al riquadro)
    return (max(1394, x0 - 34) if x0 <= 1440 else x0 - 8, 130, min(1919, x1 + 50), min(1000, y1 + 36))


def togli_piede(im):
    """Cancella il piè di pagina del video (materia, «Prof. …», «Pagina N»): l'ultima riga di scritte in basso
    (alta al massimo 34 px, sotto y=950). Al suo posto il colore del fondo, colonna per colonna."""
    a = np.asarray(im.convert("RGB")).astype(np.float32).copy()
    g = a.mean(2)
    ref = np.median(g[950:, 20:60])
    ink = (np.abs(g[950:, 60:1860] - ref) > 18).sum(1) > 6
    righe = np.where(ink)[0]
    if len(righe) == 0:
        return im
    fine = righe[-1]; ini = fine
    for y in righe[::-1][1:]:
        if ini - y > 10:
            break
        ini = y
    if fine - ini > 34:
        return im
    y0 = 950 + ini - 6
    from scipy.ndimage import median_filter
    riga = median_filter(a[y0 - 4:y0 - 1].mean(0), size=(61, 1), mode="nearest")
    if riga.min() > 247:
        riga[:] = 255
    a[y0:] = riga[None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def togli_docente(im, rq):
    """Cancella il riquadro del docente e riempie col fondo della pagina: per ogni riga, sfumatura tra il
    colore appena a sinistra e quello sul bordo destro (bianco sulle slide, blu/gradiente sulle schede scure)."""
    a = np.asarray(im.convert("RGB")).astype(np.float32).copy()
    x0, y0, x1, y1 = rq
    # M2: in alcune Parti le card arrivano fin quasi a x=1410: il riempimento comincia dopo il loro bordo
    # (bordo = avvallamento di luminosità tra x=1396 e 1422 su molte righe; l'ombra del docente non ne ha)
    if float(np.median(a[y0:y1, 1900:1915].mean(2))) > 200:
        L = a[y0:y1, 1390:1428].mean(2)
        xs_ = []
        for r_ in L:
            for x in range(6, 33):
                if r_[x] < r_[x - 3] - 6 and r_[x] < r_[x + 3] - 3 and r_[x] < 248:
                    xs_.append(x); break
        if len(xs_) > 0.1 * len(L):
            x0 = max(x0, min(1426, 1390 + int(np.percentile(xs_, 90)) + 4))
    sx = a[y0:y1, max(x0 - 14, 0):x0 - 2]
    dx = a[y0:y1, min(x1 + 2, 1917):1920] if x1 < 1917 else a[y0:y1, 1915:1920]
    sin = np.median(sx, axis=1); des = np.median(dx, axis=1)
    from scipy.ndimage import median_filter
    sin = median_filter(sin, size=(41, 1), mode="nearest"); des = median_filter(des, size=(41, 1), mode="nearest")
    sin[sin.min(1) > 247] = 255; des[des.min(1) > 247] = 255      # fondo bianco: bianco puro, niente aloni
    w = np.linspace(0, 1, x1 - x0)[None, :, None]
    a[y0:y1, x0:x1] = sin[:, None, :] * (1 - w) + des[:, None, :] * w
    # M2: sulle slide bianche il bordo sinistro può cadere sull'alone della card accesa o sull'ombra:
    # se il fondo a destra è bianco, la riga si riempie di bianco puro (niente fasce grigie)
    bianche = des.min(1) > 222      # M2: anche con un filo d'ombra della fascia a destra
    a[y0:y1, x0:x1][bianche] = 255
    # M2: resti della fascia gialla sotto il riempimento (fascia più bassa o inclinata): si allunga il riempimento
    zz = a[y1:min(y1 + 160, 1080), max(x0, 1396):x1]
    gz = (zz[..., 0] > 200) & (zz[..., 1] > 165) & (zz[..., 2] < 140)
    righe_g = np.where(gz.sum(1) > 60)[0]
    if len(righe_g) and righe_g[0] < 40:
        fine = y1 + int(righe_g.max()) + 14
        col_ = np.median(a[y1:fine, 1906:1918].reshape(-1, 3), axis=0)
        if col_.min() > 232 or np.median(a[100:1000:5, 1906:1918].reshape(-1, 3), axis=0).min() > 235:
            col_ = np.array((255, 255, 255), np.float32)
        a[y1:fine, max(x0, 1396):x1] = col_
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def _lunghe(maschera, minimo=200):
    """Tratti orizzontali continui lunghi almeno `minimo` px: [(y, x0, x1)]."""
    out = []
    for y in np.where(maschera.sum(1) >= minimo)[0]:
        m = np.concatenate(([0], maschera[y].astype(np.int8), [0]))
        d = np.diff(m)
        for x0, x1 in zip(np.where(d == 1)[0], np.where(d == -1)[0]):
            if x1 - x0 >= minimo:
                out.append((int(y), int(x0), int(x1) - 1))
    return out


def card_accesa_come_le_altre(a):
    """a: array RGB float (intero fotogramma, fondo chiaro). La card «in corso» ha bordo blu scuro, alone
    giallo, pallino e fondo più bianco: la ridisegna identica alle altre (fondo e bordo grigi, niente pallino)."""
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    blu = (b - r > 45) & (r < 120) & (b > 100)
    blu[:200] = False
    tratti = _lunghe(blu, 200)
    # raggruppa i tratti per righe consecutive -> bordi orizzontali
    gruppi = []
    for y, x0, x1 in sorted(tratti):
        for gr in gruppi:
            if y - gr["y1"] <= 3 and abs(x0 - gr["x0"]) < 8 and abs(x1 - gr["x1"]) < 8:
                gr["y1"] = y; break
        else:
            gruppi.append({"y0": y, "y1": y, "x0": x0, "x1": x1})
    bg_card = np.array((247, 248, 251), np.float32); bordo = np.array((203, 210, 222), np.float32)
    usati = set()
    for i, t in enumerate(gruppi):
        for k, bo in enumerate(gruppi):
            if k <= i or i in usati or k in usati:
                continue
            if abs(t["x0"] - bo["x0"]) < 8 and abs(t["x1"] - bo["x1"]) < 8 and bo["y0"] - t["y1"] > 18:
                x0, x1, y0, y1 = t["x0"], t["x1"], t["y0"], bo["y1"]
                interno = a[y0 + 4:y1 - 3, x0 + 4:x1 - 3]
                if interno.size == 0 or float(np.median(interno.min(2))) < 200:
                    continue        # dentro non è una card chiara (pannello blu, immagine): non si tocca
                usati.update((i, k))
                # rettangolo «vero» della card (come le altre: un poco più grande del bordo blu)
                X0, X1, Y0, Y1 = x0 - 11, x1 + 11, y0 - 6, y1 + 6
                ya, yb, xa, xb = max(Y0 - 8, 0), min(Y1 + 9, a.shape[0]), max(X0 - 17, 0), min(X1 + 18, a.shape[1])
                sub = a[ya:yb, xa:xb]
                yy, xx = np.mgrid[ya:yb, xa:xb]
                testo = sub.max(2) < 200     # il testo e le sue sfumature scure restano
                dentro = (yy >= y0 + 3) & (yy <= y1 - 3) & (xx >= x0 + 3) & (xx <= x1 - 3)
                nuovo = np.full_like(sub, 255.0)
                interno = (yy >= Y0) & (yy <= Y1) & (xx >= X0) & (xx <= X1)
                nuovo[interno] = bg_card
                vecchio_testo = dentro & testo
                nuovo[vecchio_testo] = sub[vecchio_testo]
                # sfumature chiare del testo (antialias) dentro la card: mescolo con il fondo nuovo
                leggero = dentro & ~testo & (sub.min(2) < 238)
                nuovo[leggero] = np.minimum(sub[leggero], bg_card)
                sub[:] = nuovo
                from PIL import Image as _I, ImageDraw as _D
                tmp = _I.fromarray(np.clip(a[ya:yb, xa:xb], 0, 255).astype(np.uint8))
                _D.Draw(tmp).rounded_rectangle((X0 - xa, Y0 - ya, X1 - xa, Y1 - ya), radius=12, outline=(223, 226, 237), width=2)
                a[ya:yb, xa:xb] = np.asarray(tmp).astype(np.float32)
    return a


def card_gialla_come_le_altre(a):
    """M2: slide chiare dove la card «in corso» ha il bordo GIALLO spesso e il pallino giallo (modello di Storia V):
    il bordo si ridipinge col colore interno della card e il pallino si toglie, così la card è come le altre."""
    from scipy import ndimage
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    gi = (r > 200) & (g > 165) & (b < 140) & (a.max(2) - a.min(2) > 80)
    gi[:200] = False
    if (gi[300:760, 1400:1900].sum(1) >= 150).sum() >= 25:     # M2: c'è la fascia del docente: la colonna destra non conta
        gi[:, 1395:] = False
    from scipy.ndimage import binary_closing as _bc
    gic = _bc(gi, np.ones((1, 61), bool)) | gi       # M2: il testo scuro dentro una riga gialla non spezza la riga
    tratti = [t_ for t_ in _lunghe(gic, 300) if t_[1] < 400]     # bordi di card (cominciano a sinistra), non la fascia
    righe = sorted({y for y, _, _ in tratti})
    if not righe:
        return a
    # blocchi di righe consecutive = bordi orizzontali (sopra/sotto)
    bl, cur = [], [righe[0]]
    for y in righe[1:]:
        if y - cur[-1] <= 2:
            cur.append(y)
        else:
            bl.append(cur); cur = [y]
    bl.append(cur)
    coppie = [(bl[i], bl[i + 1]) for i in range(len(bl) - 1)]
    coppie += [(b_[:1], b_[-1:]) for b_ in bl if len(b_) >= 30]      # M2: riga piena = un solo blocco alto
    for top, bot in coppie:
        if not (20 < bot[0] - top[-1] < 400):
            continue
        xs = [(x0, x1) for y, x0, x1 in tratti if y in top]
        X0, X1 = min(x for x, _ in xs), max(x for _, x in xs)
        Y0, Y1 = top[0], bot[-1]
        lato = gi[Y0:Y1 + 1, max(X0 - 12, 0):X0 + 14].mean(0)
        if lato.max() < 0.6:      # niente bordo verticale: non è una card
            continue
        t = max(len(top), 3) + 3
        if gi[Y0:Y1 + 1, X0:X1].mean() > 0.45:
            # riga PIENA di giallo (glossario, tabelle): sulle schede scure diventa come le altre righe
            sotto = a[Y1 + 25:Y1 + 60, X0 + 30:X1 - 30].reshape(-1, 3)
            sopra_ = a[max(Y0 - 60, 0):Y0 - 25, X0 + 30:X1 - 30].reshape(-1, 3)
            amb = np.concatenate([sotto, sopra_])
            amb = amb[(amb.mean(1) < 90)]
            if len(amb) < 100 or np.median(a[max(Y0 - 30, 0):Y0 - 5, X0:X1].reshape(-1, 3), axis=0).mean() > 128:
                continue        # slide chiara: ci pensa togli_evidenziatore
            fc = np.percentile(amb, 60, axis=0)
            box = a[Y0:Y1 + 1, X0:X1 + 1]
            yl = np.array((255, 215, 0), np.float32)
            al = np.clip((yl.mean() - box.mean(2)) / (yl.mean() - 20), 0, 1)       # 1 = testo scuro
            colt = box.sum(0).sum(1) * 0 + (al > 0.5).sum(0)                          # colonne con testo
            cols = np.where(colt > 0)[0]
            confine = X1 - X0
            if len(cols) > 2:
                gaps = np.diff(cols)
                k_ = int(np.argmax(gaps[: max(1, int(len(gaps) * 0.6))]))
                if gaps[k_] > 40:
                    confine = cols[k_] + gaps[k_] // 2
            xx = np.arange(box.shape[1])[None, :, None]
            col = np.where(xx < confine, np.array((150, 185, 245), np.float32), np.array((255, 255, 255), np.float32))
            box[:] = fc * (1 - al[..., None]) + col * al[..., None]
            ez = a[max(Y0 - 4, 0):Y1 + 5, max(X0 - 10, 0):min(X1 + 11, 1919)]      # resti gialli ai lati (angoli)
            gz = (ez[..., 0] > 150) & (ez[..., 0] - ez[..., 2] > 60)
            ez[gz] = fc
            from PIL import Image as _I, ImageDraw as _D
            ya2, yb2, xa2, xb2 = max(Y0 - 2, 0), Y1 + 3, max(X0 - 2, 0), min(X1 + 3, 1919)
            tmp = _I.fromarray(np.clip(a[ya2:yb2, xa2:xb2], 0, 255).astype(np.uint8))
            _D.Draw(tmp).rounded_rectangle((2, 2, X1 - X0 + 2, Y1 - Y0 + 2), radius=12, outline=(40, 52, 85), width=2)
            a[ya2:yb2, xa2:xb2] = np.asarray(tmp).astype(np.float32)
            continue
        interno = np.median(a[Y0 + t + 2:Y1 - t - 2, X0 + t + 4:X0 + t + 30].reshape(-1, 3), axis=0)
        pag = float(np.median(a[200:1000:4, 40:1400:4].reshape(-1, 3), axis=0).mean())
        if pag < 100 and interno.mean() > 200:
            # M2: card BIANCA (bordo giallo) su scheda scura: diventa scura come le altre, testo bianco
            amb = np.concatenate([a[Y1 + 25:Y1 + 60, X0 + 80:X1 - 30].reshape(-1, 3), a[max(Y0 - 60, 0):Y0 - 25, X0 + 80:X1 - 30].reshape(-1, 3)])
            amb = amb[(amb.mean(1) < 90) & ((amb.max(1) - amb.min(1)) < 50)]
            fc = np.percentile(amb, 60, axis=0) if len(amb) > 100 else np.array((14, 22, 45), np.float32)
            ya, yb, xa, xb = max(Y0 - 6, 0), Y1 + 7, max(X0 - 14, 0), min(X1 + 15, 1919)
            box = a[ya:yb, xa:xb]
            gb = (box[..., 0] > 150) & (box[..., 0] - box[..., 2] > 60)        # bordo e alone gialli
            lum_ = box.mean(2)
            al = np.clip((interno.mean() - lum_) / (interno.mean() - 40), 0, 1)
            nuovo = fc * (1 - al[..., None]) + 255 * al[..., None]
            dentro = np.zeros(lum_.shape, bool)
            dentro[Y0 - ya:Y1 - ya + 1, X0 - xa:X1 - xa + 1] = True
            sel = dentro & ~gb
            # il pallino (disco giallo col numero) resta: lo uniforma il passo «M1» delle schede scure
            pz = np.zeros(lum_.shape, bool); pz[Y0 - ya:Y1 - ya + 1, X0 - xa + t:X0 - xa + t + 62] = True
            disco = pz & ~gb & (box[..., 0] - box[..., 2] > 60)
            sel &= ~disco
            box[sel] = nuovo[sel]
            box[gb & ~disco] = fc
            continue
        fuori = np.median(a[max(Y0 - 14, 0):Y0 - 8, X0:X1].reshape(-1, 3), axis=0)
        ring = np.zeros(a.shape[:2], bool)
        ya, yb, xa, xb = max(Y0 - 4, 0), Y1 + 5, max(X0 - 16, 0), min(X1 + 17, 1919)
        ring[ya:yb, xa:xb] = True
        ring[Y0 + t:Y1 - t + 1, X0 + t + 12:X1 - t - 11] = False
        # alone giallo fuori dal bordo -> colore di fuori; bordo -> colore interno
        alone = ring & gi
        a[alone] = interno
        if interno.mean() > 128:
            mezzo = ring & ((a.max(2) - a.min(2)) > 25) & (a.min(2) > 120)
        else:   # scheda scura: resti del bordo (giallo sfumato nel blu) = pixel con rosso alto
            mezzo = ring & (a[..., 0] > interno[0] + 40) & (a[..., 0] > a[..., 2])
        a[mezzo] = interno
        # fondo come quello delle altre card (grigio chiaro), se le altre lo hanno
        reg_ = a[200:1000, 40:1400]
        cand = (reg_.min(2) > 232) & (reg_.max(2) < 250) & ((reg_.max(2) - reg_.min(2)) < 12)
        cand[Y0 - 200:Y1 - 200 + 1, max(X0 - 40, 0):X1 - 40 + 1] = False
        if interno.mean() > 128 and cand.mean() > 0.04:
            bgc = np.median(reg_[cand], axis=0)
            box = a[Y0 + 2:Y1 - 1, X0 + 2:X1 - 1]
            w_ = np.clip((box.min(2) - 200) / 50.0, 0, 1)[..., None]       # bianco -> fondo; testo resta
            box[:] = box * (1 - w_) + (box * 0 + bgc) * w_ * 1.0 + box * 0
            from PIL import Image as _I, ImageDraw as _D
            ya2, yb2, xa2, xb2 = max(Y0 - 3, 0), Y1 + 4, max(X0 - 3, 0), X1 + 4
            tmp = _I.fromarray(np.clip(a[ya2:yb2, xa2:xb2], 0, 255).astype(np.uint8))
            _D.Draw(tmp).rounded_rectangle((3, 3, X1 - X0 + 3, Y1 - Y0 + 3), radius=14, outline=(223, 226, 237), width=2)
            a[ya2:yb2, xa2:xb2] = np.asarray(tmp).astype(np.float32)
            interno = bgc
        # pallino: componenti compatte a sinistra, dentro la card, prima del testo
        z = a[Y0 + t:Y1 - t, X0 + t:X0 + t + 75]
        diff = np.abs(z - interno).max(2) > 40
        lab, n = ndimage.label(diff)
        for sl in ndimage.find_objects(lab):
            if sl is None:
                continue
            h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
            cy, cx = (sl[0].start + sl[0].stop) // 2, (sl[1].start + sl[1].stop) // 2
            centro = z[cy, cx]
            if 10 <= h <= 40 and 10 <= w <= 40 and abs(h - w) <= 8 and sl[1].stop < 60 and \
                    np.abs(centro - interno).max() > 20:
                z[max(sl[0].start - 2, 0):sl[0].stop + 2, max(sl[1].start - 2, 0):sl[1].stop + 2] = interno
        if interno.mean() <= 128 and Y0 > 260:
            # scheda scura: la riga accesa ha il fondo più chiaro e niente pallino; prende fondo e pallino della card sopra
            sopra = a[Y0 - 60:Y0 - 22, X0 + 60:min(X0 + 700, X1)].reshape(-1, 3)
            sopra = sopra[(sopra.mean(1) < 100) & ((sopra.max(1) - sopra.min(1)) < 50)]
            if len(sopra) > 50:
                fc = np.percentile(sopra, 30, axis=0)
                box = a[Y0 + 1:Y1, X0 + 1:X1]
                w_ = np.clip((box.max(2) - 120) / 90.0, 0, 1)[..., None]     # testo chiaro (bianco o giallo) resta
                box[:] = box * w_ + fc * (1 - w_)
                # pallino della card sopra
                zs = a[max(Y0 - 140, 0):Y0 - 10, X0 + 5:X0 + 70]
                lab_, n_ = ndimage.label(zs.min(2) > 75)
                obj = [o_ for o_ in ndimage.find_objects(lab_) if o_ is not None and
                       6 <= o_[0].stop - o_[0].start <= 24 and 6 <= o_[1].stop - o_[1].start <= 24]
                if obj:
                    o_ = obj[-1]
                    patch = zs[max(o_[0].start - 3, 0):o_[0].stop + 3, max(o_[1].start - 3, 0):o_[1].stop + 3].copy()
                    righe_t = np.where((a[Y0 + 4:Y1 - 4, X0 + 60:X1].min(2) > 200).sum(1) > 15)[0]
                    if len(righe_t):
                        r0 = righe_t[0]; r1 = r0
                        while r1 + 1 in set(righe_t) and r1 - r0 < 60:
                            r1 += 1
                        cy = Y0 + 4 + (r0 + r1) // 2
                        py = cy - patch.shape[0] // 2; px = X0 + 5 + max(o_[1].start - 3, 0)
                        a[py:py + patch.shape[0], px:px + patch.shape[1]] = patch
    return a


def _etichette(mask):
    from scipy import ndimage
    return ndimage.label(mask, structure=np.ones((3, 3)))


def togli_evidenziatore(a, rq):
    """La parola chiave della card «in corso» è su un evidenziatore giallo pieno: lo si toglie e il testo
    (scuro) diventa del colore delle parole chiave delle altre card (azzurro sulle schede scure, blu Telesio
    sulle slide bianche). Così tutte le card sono uguali e la parola resta leggibile."""
    from scipy import ndimage
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    gi = (r > 200) & (g > 165) & (b < 140) & (a.max(2) - a.min(2) > 80)
    gi[:150] = False
    if rq is not None:
        gi[rq[1]:rq[3], rq[0]:] = False
    lab, n = ndimage.label(ndimage.binary_closing(gi, np.ones((5, 5))))
    Y = np.array((250, 222, 20), np.float32)
    for sl in ndimage.find_objects(lab):
        if sl is None:
            continue
        h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
        if not (14 <= h <= 95 and w >= 1.8 * h and w >= 60):
            continue
        box = a[sl]
        if gi[sl].mean() < 0.35:
            continue
        # M2: su scheda scura una riga di testo GIALLO (pillola in corso) non è un evidenziatore
        _ya, _yb, _xa, _xb = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        _int = np.concatenate([a[max(_ya - 6, 0):_ya - 2, _xa:_xb].reshape(-1, 3), a[_yb + 2:_yb + 6, _xa:_xb].reshape(-1, 3)])
        if len(_int) and np.median(_int, axis=0).mean() < 128 and gi[sl].mean() < 0.6:
            continue
        # M2: su scheda scura un evidenziatore vero ha i bordi gialli pieni (sopra e sotto); le grandi scritte gialle no
        if len(_int) and np.median(_int, axis=0).mean() < 128:
            gsl = gi[sl]
            if min(gsl[:3].mean(), gsl[-3:].mean()) < 0.7:
                continue
        ya, yb, xa, xb = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        intorno = np.concatenate([a[max(ya - 6, 0):ya - 2, xa:xb].reshape(-1, 3), a[yb + 2:yb + 6, xa:xb].reshape(-1, 3)])
        fondo = np.median(intorno, axis=0) if len(intorno) else np.array((247, 248, 251), np.float32)
        if len(intorno) and float(np.abs(intorno - fondo).max(1).mean()) > 25:
            continue        # attorno non c'è un fondo uniforme: è una foto o un dipinto, non un evidenziatore
        scuro = fondo.mean() < 128
        parola = np.array((150, 185, 245) if scuro else (32, 96, 175), np.float32)
        # quanto ogni pixel è «testo» (scuro) invece che giallo
        d = np.clip((Y.mean() - box.mean(2)) / (Y.mean() - 25.0), 0, 1)[..., None]
        a[sl] = fondo * (1 - d) + parola * d
    return a


def card_uguali(im):
    """Tutte le card leggibili allo stesso modo: scurisce il testo grigio delle card attenuate (fondo chiaro)
    o schiarisce quello delle card attenuate (fondo scuro) e toglie il giallo dell'evidenziazione."""
    # il riquadro del docente si tratta prima (poi viene cancellato): lo escludiamo
    rq = riquadro_docente(im)
    a = togli_evidenziatore(np.asarray(im).astype(np.float32).copy(), rq)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    H, W = a.shape[:2]
    reg = a[200:, :].copy()
    mx, mn = reg.max(2), reg.min(2)
    giallo = (reg[..., 0] > 200) & (reg[..., 1] > 170) & (reg[..., 2] < 140) & (mx - mn > 80)
    lum = reg.mean(2)
    chiaro = float(np.median(lum)) > 150
    if not chiaro:      # M2: anche sulle schede scure la card accesa (bordo e pallino gialli) diventa come le altre
        a = card_gialla_come_le_altre(a)
        reg = a[200:, :].copy(); mx, mn = reg.max(2), reg.min(2); lum = reg.mean(2)
        giallo = (reg[..., 0] > 200) & (reg[..., 1] > 170) & (reg[..., 2] < 140) & (mx - mn > 80)
    out = reg.copy()
    # foto e dipinti non si toccano: zone dove quasi niente è colore di fondo (finestra 41 px)
    from scipy.ndimage import uniform_filter
    _med = np.median(reg.reshape(-1, 3), axis=0)
    if chiaro:
        _fondo = (np.abs(reg - _med).max(2) < 28) | (reg.min(2) > 235)
    else:   # schede scure: fondo sfumato, si schiarisce tutto in modo uniforme (come prima)
        _fondo = np.ones(reg.shape[:2], bool)
    foto = uniform_filter(_fondo.astype(np.float32), size=41) < 0.3
    if chiaro:
        full = np.asarray(im).astype(np.float32)
        full = card_accesa_come_le_altre(full)
        full = card_gialla_come_le_altre(full)     # M2
        reg = full[200:, :].copy(); out = reg.copy(); mx, mn = reg.max(2), reg.min(2)
        giallo = (reg[..., 0] > 200) & (reg[..., 1] > 170) & (reg[..., 2] < 140) & (mx - mn > 80)
        grigio = (mx - mn < 30) & (mx < 225) & ~foto
        giallo &= ~foto
        v = reg[..., 0]
        scuro = v * (v / 225.0) ** 1.6
        for ch in range(3):
            out[..., ch] = np.where(grigio, scuro, reg[..., ch])
        fill = (203, 210, 222)
    else:
        w = np.clip((lum - 70) / 60.0, 0, 1) * 0.85 * (~foto)          # schiarisce il testo attenuato
        w = w * np.clip((115 - (mx - mn)) / 30.0, 0, 1)      # M2: solo il testo grigio, non i bagliori blu dello sfondo
        for ch in range(3):
            out[..., ch] = reg[..., ch] + (255 - reg[..., ch]) * w
        fill = (70, 86, 124)
        # M2: il testo giallo della riga in corso diventa bianco come le altre (prima restava «vuoto»)
        gtxt = (reg[..., 0] - reg[..., 2] > 50) & (reg[..., 0] > 90) & ~foto
        mxrg = np.maximum(reg[..., 0], reg[..., 1])
        for ch in range(3):
            out[..., ch] = np.where(gtxt, np.maximum(mxrg, out[..., ch]), out[..., ch])
        # M1: il bordo giallo della riga «in corso» (tratti lunghi) diventa come il bordo delle altre righe:
        # nessuna riga evidenziata
        from scipy.ndimage import binary_opening, binary_dilation
        largo = binary_opening(gtxt, np.ones((1, 7), bool))
        bordo = binary_opening(gtxt, np.ones((1, 120), bool)) | (binary_opening(gtxt, np.ones((46, 1), bool)) & ~largo)   # M2: 46 px, le lettere alte non sono bordo
        bordo = binary_dilation(bordo, np.ones((3, 3), bool)) & (gtxt | (reg.max(2) > 120))
        for ch, val in enumerate((52, 66, 102)):
            out[..., ch] = np.where(bordo, val, out[..., ch])
        # il pallino giallo col numero diventa come gli altri: tondo blu, numero bianco
        from scipy import ndimage as _nd
        lab_, n_ = _nd.label(gtxt & ~bordo)
        for sl in _nd.find_objects(lab_):
            if sl is None:
                continue
            h_, w_ = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
            if 16 <= h_ <= 48 and 16 <= w_ <= 48 and abs(h_ - w_) <= 8 and sl[1].start < 260 and not gtxt[sl[0], sl[1].stop + 1:sl[1].stop + 15].any() and not gtxt[sl[0], max(sl[1].start - 15, 0):max(sl[1].start - 1, 0)].any():   # M2: pallino isolato (le lettere hanno vicine altre lettere)
                y_, x_ = slice(sl[0].start - 2, sl[0].stop + 2), slice(sl[1].start - 2, sl[1].stop + 2)
                sub = reg[y_, x_]; o_ = out[y_, x_]
                gg = (sub[..., 0] - sub[..., 2] > 50) & (sub[..., 0] > 90)
                num = (sub.max(2) < 110) & binary_dilation(gg, np.ones((5, 5), bool))
                for ch, val in enumerate((40, 96, 200)):
                    o_[..., ch] = np.where(gg, val, o_[..., ch])
                for ch in range(3):
                    o_[..., ch] = np.where(num, 255, o_[..., ch])
        giallo = np.zeros_like(giallo)
    if rq is not None:     # non toccare il riquadro del docente: sparisce comunque
        r0, r1 = max(rq[1] - 200, 0), max(rq[3] - 200, 0)
        out[r0:r1, rq[0]:] = reg[r0:r1, rq[0]:]
        giallo[r0:r1, rq[0]:] = False
    for ch, val in enumerate(fill):
        out[..., ch] = np.where(giallo, val, out[..., ch])
    a[200:, :] = out
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def copertina_disegnata(fs, materia, titolo, argomenti):
    from PIL import ImageDraw, ImageFont
    W, H = 1920, 1080
    im = Image.new("RGB", (W, H), "white")
    # logo: dalla prima schermata bianca del video (in alto a sinistra)
    im.paste(Image.open(os.path.join(_CAR, "logo_telesio.png")).convert("RGB"), (60, 30))
    d = ImageDraw.Draw(im)
    F = lambda n, sz: ImageFont.truetype(os.path.join(_CAR, n), sz)
    d.line((80, 124, 1840, 124), fill=(221, 227, 238), width=2)
    etich = (materia.upper() + " · VIDEOLEZIONE")
    xx = 80
    for ch in etich:                     # lettere spaziate come nelle copertine
        d.text((xx, 148), ch, font=F("Figtree-Bold.ttf", 22), fill=(32, 96, 175))
        xx += d.textlength(ch, font=F("Figtree-Bold.ttf", 22)) + 5
    ft = F("BricolageGrotesque-ExtraBold.ttf", 76)
    righe, cur = [], ""
    for w in titolo.upper().split():
        if d.textlength((cur + " " + w).strip(), font=ft) > 1250 and cur:
            righe.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    righe.append(cur)
    y = 290
    for r in righe:
        d.text((80, y), r, font=ft, fill=(11, 21, 48)); y += 82
    d.rectangle((80, y + 24, 165, y + 30), fill=(32, 96, 175))
    if argomenti:
        y0 = max(y + 90, 560)
        fa = F("Figtree-Regular.ttf", 28)
        col = (len(argomenti) + 1) // 2
        h = 90 + col * 58
        d.rounded_rectangle((80, y0, 1350, y0 + h), radius=18, fill=(247, 248, 251), outline=(223, 226, 237), width=2)
        d.rounded_rectangle((120, y0 + 30, 276, y0 + 60), radius=10, fill=(232, 239, 250))
        d.text((135, y0 + 34), "A R G O M E N T I", font=F("Figtree-Bold.ttf", 17), fill=(32, 96, 175))
        for i, t in enumerate(argomenti):
            cx, cy = 130 + (i // col) * 610, y0 + 85 + (i % col) * 58
            d.ellipse((cx, cy + 12, cx + 9, cy + 21), fill=(32, 96, 175))
            tt = t if d.textlength(t, font=fa) < 560 else t[:40] + "…"
            d.text((cx + 25, cy), tt, font=fa, fill=(11, 21, 48))
    return im


def ocr_pagina(ocr, img):
    res, _ = ocr(np.asarray(img))
    return res or []


def titolo_scheda(righe):
    """Titolo dell'argomento: le righe di testo più alte (non l'etichetta piccola)."""
    h = lambda b: max(p[1] for p in b) - min(p[1] for p in b)
    righe = [x for x in righe if x[1].strip()]
    if not righe:
        return "Argomento"
    hm = max(h(x[0]) for x in righe)
    gr = [x for x in righe if h(x[0]) > hm * 0.6]
    gr.sort(key=lambda x: min(p[1] for p in x[0]))
    return " ".join(x[1].strip() for x in gr)


def testo_invisibile(c, righe, x0, y0, w, h, iw, ih):
    for box, txt, conf in righe:
        try:
            if float(conf) < 0.5 or not txt.strip():
                continue
        except Exception:
            pass
        xs = [p[0] for p in box]; ys = [p[1] for p in box]
        bx, bw = min(xs), max(xs) - min(xs)
        by, bh = min(ys), max(ys) - min(ys)
        fs = max(4, bh * h / ih * 0.8)
        px = x0 + bx * w / iw
        py = y0 + h - (by + bh * 0.85) * h / ih
        t = c.beginText()
        t.setTextRenderMode(3)
        t.setFont("Helvetica", fs)
        tw = pdfmetrics.stringWidth(txt, "Helvetica", fs)
        t.setHorizScale(100 * (bw * w / iw) / tw if tw else 100)
        t.setTextOrigin(px, py)
        try:
            t.textOut(txt.replace("’", "'"))
        except Exception:
            t.textOut(txt.encode("latin-1", "replace").decode("latin-1"))
        c.drawText(t)


def piede(c, materia, n):
    c.setFillColorRGB(*BLU_NOTTE)
    c.setFont(FB, 8)
    y = MARG + 2 * mm
    c.drawString(MARG, y, materia.upper())
    c.drawRightString(A4W - MARG, y, "Pagina %d" % n)


def frame_alta(video, t, dest):
    """Fotogramma a piena risoluzione al tempo t (in secondi del video)."""
    sh(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", video, "-frames:v", "1", dest])
    for dt in (0.5, 1.0, 2.0, 3.0):      # M2: oltre la fine del video ffmpeg non scrive nulla: si torna indietro
        if os.path.exists(dest):
            break
        sh(["ffmpeg", "-v", "error", "-y", "-ss", str(max(0.0, t - dt)), "-i", video, "-frames:v", "1", dest])
    return Image.open(dest).convert("RGB")


def main():
    global CROP_BASSO, SH, JPG_Q, TITOLO_LEZ
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True); ap.add_argument("--timeline", required=True)
    ap.add_argument("--materia", required=True); ap.add_argument("--titolo", required=True)
    ap.add_argument("--out", required=True); ap.add_argument("--lavoro", default="lavoro_dispensa")
    ap.add_argument("--scheda", help="scheda_pubblicazione_ParteN.json: titoli esatti degli argomenti")
    ap.add_argument("--mappe-out", help="PDF delle mappe (copertina MAPPE, indice, una mappa per pagina)")
    ap.add_argument("--togli-docente", default=None,
                    help="x0,y0,x1,y1 (px a 1920x1080); se manca lo trova da sola (tondo o 4:3 + fascia)")
    ap.add_argument("--solo-elenco", action="store_true", help="scrive solo l'elenco delle schermate")
    ap.add_argument("--solo-mappe", action="store_true", help="fa solo il PDF MAPPE (copertina MAPPE + mappe)")
    a = ap.parse_args()
    a.togli_docente = tuple(int(v) for v in a.togli_docente.split(",")) if a.togli_docente else None

    fs = estrai_1fps(a.video, a.lavoro + "/f1")
    TITOLO_LEZ = a.titolo
    if a.solo_mappe:
        from rapidocr_onnxruntime import RapidOCR
        ocr = RapidOCR()
        CROP_BASSO = 0; SH = SW * 1080 / 1920
        os.makedirs(a.lavoro + "/hi", exist_ok=True)
        tit_arg = [x["titolo"] for x in json.load(open(a.scheda))["argomenti"]] if a.scheda else []
        cim = copertina_disegnata(fs, a.materia, a.titolo, tit_arg)
        cop = (cim, ocr_pagina(ocr, cim), "C", "COPERTINA", "", False)
        mappe, voci = [], []
        for tm, imm, rr in trova_mappe(fs, ocr, a.video, a.lavoro):
            big = mappa_grande(imm)
            mappe.append((big, ocr_pagina(ocr, big), "M", "MAPPA", "", False)); voci.append((titolo_mappa(rr, imm), len(mappe) - 1))
        if not mappe:
            print("nessuna mappa: PDF MAPPE non scritto"); return
        scrivi(a.mappe_out, a, cop, mappe, "Mappe", voci, "MAPPE")
        return
    tl = json.load(open(a.timeline))
    cop = None
    if not any(e[0] == "COPERTINA" for e in tl):
        cop = trova_copertina(fs)
        print("copertina a", cop)
    sc = scegli(tl, fs, cop)
    json.dump(sc, open(a.lavoro + "/schermate.json", "w"))
    print("schermate scelte:", len(sc))
    if a.solo_elenco:
        return

    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR()
    CROP_BASSO = 0          # schermata intera (277x156 mm): il piè di pagina del video si cancella, non si taglia
    SH = SW * 1080 / 1920
    # argomenti: titolo di ogni sezione T -> pagina
    pagine = []   # (img, righe_ocr, tipo, chiave)
    TEMPI = {}
    os.makedirs(a.lavoro + "/hi", exist_ok=True)
    from PIL import ImageDraw
    def da_scartare(testo):
        t = testo.replace("’", "'")
        tn = re.sub(r"\s+", "", t)
        return (("domande" in t and ("80%" in t or "80 %" in t)) or "verificafinale" in tn or "almenol'80" in tn
                or "percontinuarealmeno" in tn or "rispondialledomande" in tn     # M2: scheda del quiz
                or "verificadisbarramento" in tn or "sbarramento" in tn
                or "tutti i contenuti riprodotti" in t or t.strip().startswith("grazie") or " grazie " in " " + t[:25] + " "
                or re.search(r"\bquiz\b|@uiz|finedellalezione|finedellaparte|finedellaprimaparte|civediamo|grazieper"
                             r"|arrivederci|allaprossima|grazieperaverseguito", t.replace(" ", "") if False else t + " " + tn)
                or re.search(r"(^|\s)fine(\s|$)", re.sub(r"centro ?studi|telesio", "", t).strip()[:12]))
    def prepara(raw, ty, normalizza):
        """Il docente si toglie SOLO nelle schermate del docente (pezzi D) e SOLO nel suo rettangolo fisso
        (riquadro 4:3 a x=1428, y=148 + fascia + ombra), quando la fascia gialla c'è. Card uguali solo nelle
        slide e nelle schede di testo, e mai sopra dipinti e foto. Animazioni, mappe, titoli: intatti."""
        im = raw.copy()
        if normalizza and ty in ("D", "R", "A", "GLOSS", "RIPFIN", "SP"):      # compiti: una card sola, intatta
            im = card_uguali_sicura(im)
        if ty == "D":
            rq = a.togli_docente or riquadro_docente(raw)
            if rq:
                im = togli_docente(im, (1394, 130, 1895, max(620, min(1000, rq[3]))))
        im = togli_piede(im)
        if im.width > JPG_W:
            im = im.resize((JPG_W, round(JPG_W * im.height / im.width)), Image.LANCZOS)
        return im
    ancora = False
    ultima_picc = None
    for t, ty, k in sc:
        if ty == "TI":
            ancora = True; continue
        if ty == "C":
            continue        # la copertina si disegna sempre (mai un fotogramma del video)
        raw = None; riserva = None
        for dt in ((0, 0.5, 1, -0.5, 1.5, -1, 2, 2.5, 3, 3.5, -1.5, 4, 4.5, 5, -2, -2.5) if ty == "T" else (0, -1, -2, 1, -3, 2, -4, 3)):     # se sbiadita o vuota, un secondo vicino
            tt = max(0.0, t + dt)
            r_ = frame_alta(a.video, tt + 0.5, "%s/hi/%07.2f.png" % (a.lavoro, tt))     # il fotogramma 1 fps i è a i+0,5 s
            fermo = lambda fs_, t_: fermo_prima(fs_, t_) and (ty not in ("COMPITI", "GLOSS", "RIPFIN", "R", "D") or fermo_prima(fs_, t_ + 1, 1.5))
            if not (ty == "C" or fermo(fs, tt)) and riserva is not None:
                continue        # in movimento e c'è già una riserva: inutile preparare la pagina
            if difetto(prepara(r_, ty, False)) is not None:
                continue
            if ty == "T":       # scheda di titolo: blu notte pieno, mai mentre sfuma sulla slide (col docente sotto)
                x_ = np.asarray(r_.convert("RGB").resize((240, 135)), dtype=np.int16)
                bl = (x_[..., 2] - x_[..., 0] > 0.4 * x_[..., 2]) & (x_[..., 2] > 35)    # blu saturo (notte o acceso)
                if bl.mean() < 0.5:
                    continue
            pr = prepara(r_, ty, True)
            if ty not in ("C", "T", "M") and difetto(pr) is not None:
                continue
            if ty == "C" or fermo(fs, tt):
                raw = r_; t = tt; pronta = pr; break
            if riserva is None:
                riserva = (r_, tt, pr)
        if raw is None and riserva is not None and ty == "A":      # animazione che non si ferma mai: il primo fotogramma pulito
            raw, t, pronta = riserva
        if raw is None:
            if ty == "T":
                ancora = True       # il segnalibro dell'argomento va sulla pagina dopo
            print("   scartata (vuota/sbiadita):", k, t); continue
        im = pronta
        # doppione evidente (stessa immagine della pagina prima): si scarta senza OCR (che è la parte lenta)
        picc = np.asarray(im.convert("L").resize((192, 108)), dtype=np.float32)
        if pagine and ty not in ("T", "C", "M", "COMPITI") and pagine[-1][2] not in ("C",) and ultima_picc is not None \
                and float(np.abs(picc - ultima_picc).mean()) < 0.8:
            print("   doppione (immagine):", k, t); continue
        righe = ocr_pagina(ocr, im)
        # piè di pagina del video rimasto (es. scritte vicine alla fascia): se l'OCR vede «Prof./Mazzotti» in basso,
        # si cancella la fascia da lì in giù e le sue righe escono dal testo
        nome_basso = [x for x in righe if re.search(r"\bprof\b|mazzotti", x[1], re.I) and min(p[1] for p in x[0]) > 850]
        if nome_basso:
            yb = int(min(min(p[1] for p in x[0]) for x in nome_basso)) - 8
            arr = np.asarray(im).astype(np.float32).copy()
            from scipy.ndimage import median_filter
            riga = median_filter(arr[yb - 4:yb - 1].mean(0), size=(61, 1), mode="nearest")
            if riga.min() > 247:
                riga[:] = 255
            arr[yb:] = riga[None]
            im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
            righe = [x for x in righe if min(p[1] for p in x[0]) < yb]
        testo = " ".join(x[1] for x in righe).lower()
        nero = (np.asarray(raw.convert("RGB").resize((192, 108))).max(2) < 22).mean()
        if ty not in ("C",) and nero > 0.6:
            print("   scartata (sigla, fondo nero):", k, t); continue
        if ty == "T" and re.search(r"\bquiz\b|@uiz", testo):
            ancora = True; print("   scartata (titolo sovrapposto al quiz):", k, t); continue
        if "videolezione" in re.sub(r"\s+", "", testo) and ty not in ("T",):
            print("   scartata (copertina del video: la copertina si disegna):", k, t); continue
        if re.search(r"mappa ?concettuale|mappa ?del ?professore", testo) and len(_parole(righe)) < 4:
            print("   scartata (titolo di mappa senza mappa):", k, t); continue
        if ty not in ("C", "T") and da_scartare(testo):
            print("   scartata (quiz/verifica/grazie):", k, t); continue
        if ty not in ("C", "T") and re.search(r"\bprof\b\.?|mazzotti|giorgio mazz", testo):
            # M2: il docente non compare mai: se il suo nome resta nel testo è un passaggio: pagina scartata
            print("   scartata (nome del docente nel fotogramma):", k, t); continue
        tns = re.sub(r"\s+", "", testo)   # M2: l'OCR a volte attacca le parole («concettocentrale»)
        if "concettocentrale" in tns or ("dateesequenze" in tns and "esempieopere" in tns):
            print("   mappa (legenda): va nel PDF MAPPE, non in dispensa:", k, t); continue
        norm = re.sub(r"[^a-z0-9]", "", testo)
        if pagine and ty not in ("T", "C", "COMPITI") and pagine[-1][2] != "M" and norm and difflib.SequenceMatcher(None, norm, pagine[-1][4]).ratio() >= 0.93:
            print("   doppione:", k, t); continue
        if ancora and ty not in ("T", "C"):
            ty_ancora, ancora = True, False
        else:
            ty_ancora = False
        pagine.append((im, righe, ty, k, norm, ty_ancora)); TEMPI[id(im)] = t; ultima_picc = picc
        print("  ", k, t, ty, len(righe), "righe", flush=True)
        zl = zoom_libro(im, righe) if ty == "D" else None
        if zl is not None:      # testo del libro troppo piccolo: anche il ritaglio a tutta pagina
            pagine.append((zl, ocr_pagina(ocr, zl), "Z", k, norm + "zoom", False))
            print("   + pagina ingrandita (testo del libro)", flush=True)

    # card che si accendono una alla volta (o compaiono una alla volta): UNA pagina per slide, quella con tutte
    # le card. Se il testo di una pagina è quasi tutto contenuto nella pagina dopo (stesso pezzo), si tiene solo
    # quella dopo (Sara: «card tutte uguali», niente pagine ripetute per ogni card accesa).
    def _righe(r):
        return {re.sub(r"[^a-z0-9]", "", x[1].lower()) for x in r if len(re.sub(r"[^a-z0-9]", "", x[1].lower())) >= 4}
    def _dentro(A, B):
        return sum(1 for x in A if x in B or any((x in y or y in x) for y in B if min(len(x), len(y)) >= 6))
    # una slide (o scheda di ripasso) presa più volte mentre le card si accendono o compaiono: resta la versione
    # che contiene le altre. Si confronta con le pagine vicine (6 prima e 6 dopo), non solo con quella accanto.
    ESCL = ("T", "C", "M", "COMPITI", "Z")
    R_ = [_righe(p_[1]) for p_ in pagine]
    via = [False] * len(pagine)
    for q in range(len(pagine)):
        if pagine[q][2] in ESCL or not R_[q]:
            continue
        for r in range(max(0, q - 6), min(len(pagine), q + 7)):
            if r == q or via[r] or pagine[r][2] in ESCL or not R_[r]:
                continue
            if _dentro(R_[q], R_[r]) >= 0.85 * len(R_[q]) and (len(R_[r]) > len(R_[q]) or (len(R_[r]) == len(R_[q]) and r > q)):
                via[q] = True
                if pagine[q][5]:        # il segnalibro dell'argomento passa alla prima pagina tenuta dopo
                    for u in range(q + 1, len(pagine)):
                        if not via[u]:
                            pagine[u] = pagine[u][:5] + (True,); break
                break
    tolte = sum(via)
    if tolte:
        print("   pagine tolte perché contenute in una pagina vicina (card accese una alla volta):", tolte)
    pagine = [p_ for q, p_ in enumerate(pagine) if not via[q]]
    # compiti: per ogni compito resta l'ultima pagina che lo mostra (nessuno si perde); le pagine senza numero
    # (apertura, «Svolgi i compiti…») una volta sola
    def _numeri(p_):
        return set(int(x) for x in re.findall(r"(?:compito|esercizio)\s*(\d+)", " ".join(y[1] for y in p_[1]).lower()))
    nc = [(_numeri(p_) if p_[2] == "COMPITI" else None) for p_ in pagine]
    ok_ = []
    visti_tx = set()
    for q, p_ in enumerate(pagine):
        if nc[q] is None:
            ok_.append(p_); continue
        if nc[q]:
            dopo = set().union(*[nc[r] for r in range(q + 1, len(pagine)) if nc[r]]) if q + 1 < len(pagine) else set()
            if nc[q] <= dopo:
                continue
            ok_.append(p_)
        else:
            key_ = p_[4][:60]
            if key_ in visti_tx:
                continue
            visti_tx.add(key_); ok_.append(p_)
    numeri_tot = sorted(set().union(*[x for x in nc if x])) if any(nc_ for nc_ in nc if nc_) else []
    if numeri_tot:
        print("   compiti in dispensa:", numeri_tot)
    pagine = ok_
    # mappe costruite ramo per ramo: di una serie di fotogrammi consecutivi della stessa mappa tengo la più completa
    pulite = []
    for p_ in pagine:
        if pulite and p_[2] == "M" and pulite[-1][2] == "M":
            prima, ora = _parole(pulite[-1][1]), _parole(p_[1])
            stessa = (p_[3] == pulite[-1][3] and not p_[3].startswith("MAPFIN")) or (prima and len(prima & ora) >= 0.7 * len(prima))
            if stessa:      # la stessa mappa costruita ramo per ramo: resta la più completa
                if len(p_[1]) >= len(pulite[-1][1]):
                    pulite[-1] = p_
                continue
        pulite.append(p_)
    pagine = pulite
    # M2: per ogni mappa si cerca, attorno al suo tempo, il fotogramma con la mappa INTERA e senza riquadro
    # acceso (stessa domanda in alto); poi si tolgono le mappe rimaste doppie
    nuove = []
    for p_ in pagine:
        if p_[2] == "M" and id(p_[0]) in TEMPI:
            i_best = mappa_migliore(fs, TEMPI[id(p_[0])])
            if i_best is not None:
                r_ = frame_alta(a.video, float(i_best), "%s/hi/m%07.2f.png" % (a.lavoro, float(i_best)))
                _b = np.asarray(r_.convert("RGB"))
                if ((_b[..., 0] > 230) & (_b[..., 1] > 200) & (_b[..., 2] < 70)).mean() >= 0.002:
                    # riquadro ancora giallo fino alla fine: si cerca la dissolvenza nei secondi dopo
                    for dtf in np.arange(0.5, 8.01, 0.4):
                        tf = round(float(i_best) + float(dtf), 2)
                        rf = frame_alta(a.video, tf, "%s/hi/f%07.2f.png" % (a.lavoro, tf))
                        rest = mappa_da_dissolvenza(r_, rf)
                        if rest is not None:
                            print("   mappa senza giallo (dalla dissolvenza):", p_[3], tf)
                            r_ = rest; break
                        if np.asarray(rf.convert("L")).mean() < 60:
                            break
                if difetto(prepara(r_, "C", False)) is None:
                    im2 = prepara(r_, "M", False); rr = ocr_pagina(ocr, im2)
                    if len(rr) >= len(p_[1]) - 1:
                        p_ = (im2, rr, "M", p_[3], re.sub(r"[^a-z0-9]", "", " ".join(x[1] for x in rr).lower()), p_[5])
                        print("   mappa intera:", p_[3], i_best, len(rr), "righe")
        if nuove and p_[2] == "M" and nuove[-1][2] == "M" and \
                difflib.SequenceMatcher(None, p_[4], nuove[-1][4]).ratio() >= 0.9:
            if len(p_[1]) > len(nuove[-1][1]):
                nuove[-1] = p_
            continue
        nuove.append(p_)
    pagine = nuove
    # M2: una slide con le card che scorrono (finestra di 3) dava una pagina per ogni card accesa. Si tiene una
    # pagina solo se ha card che non si vedono già nella pagina tenuta prima o nella pagina dopo (stessa slide)
    def _testa_corpo(p_):
        im_ = p_[0]; W_, H_ = im_.width, im_.height
        testa, corpo = [], set()
        for x in p_[1]:
            try:
                ys_ = [q[1] for q in x[0]]; xs_ = [q[0] for q in x[0]]
            except Exception:
                continue
            yc, xc = sum(ys_) / len(ys_), min(xs_)
            t_ = re.sub(r"[^a-z0-9]", "", x[1].lower())
            if not t_:
                continue
            if yc < 0.21 * H_:
                testa.append(t_)
            elif yc < 0.9 * H_ and xc < 0.72 * W_ and len(t_) > 6:
                corpo.add(t_)
        return "".join(testa), corpo
    info = [_testa_corpo(p_) for p_ in pagine]
    tenere = [True] * len(pagine)
    ult = None
    for i, p_ in enumerate(pagine):
        if p_[2] in ("C", "T", "M", "COMPITI", "Z") or p_[5] or not info[i][0]:
            ult = None; continue
        if not info[i][1]:      # M2: slide ancora vuota (es. tabella con la sola intestazione): se dopo c'è la stessa piena, via
            j = i + 1
            if j < len(pagine) and pagine[j][2] not in ("C", "T", "M", "COMPITI", "Z") and info[j][1] and info[j][0] and \
                    difflib.SequenceMatcher(None, info[j][0], info[i][0]).ratio() > 0.9:
                tenere[i] = False
                print("   slide ancora vuota:", p_[3])
            ult = None; continue
        stesso = lambda j: 0 <= j < len(pagine) and pagine[j][2] not in ("C", "T", "M", "COMPITI", "Z") and not pagine[j][5] \
            and info[j][0] and difflib.SequenceMatcher(None, info[j][0], info[i][0]).ratio() > 0.9
        visto = set()
        for j_ in range(max(0, i - 10), i):      # M2: tutte le pagine tenute della stessa slide poco prima
            if tenere[j_] and stesso(j_):
                visto |= set(info[j_][1])
        dopo = info[i + 1][1] if stesso(i + 1) else set()
        def coperta(w, insieme):
            return any(w == v or (len(w) > 12 and (w in v or v in w)) or difflib.SequenceMatcher(None, w, v).ratio() > 0.9 for v in insieme)
        if (visto or dopo) and all(coperta(w, visto | dopo) for w in info[i][1]):
            tenere[i] = False
            print("   card già viste (stessa slide):", p_[3])
            continue
        ult = i
    pagine = [p_ for i, p_ in enumerate(pagine) if tenere[i]]
    # M2: una slide con le card che scorrono (finestra di 3) dava una pagina per ogni card accesa. Si tiene una
    # pagina solo se ha card che non si vedono già nella pagina tenuta prima o nella pagina dopo (stessa slide)
    def _testa_corpo(p_):
        im_ = p_[0]; W_, H_ = im_.width, im_.height
        testa, corpo = [], set()
        for x in p_[1]:
            try:
                ys_ = [q[1] for q in x[0]]; xs_ = [q[0] for q in x[0]]
            except Exception:
                continue
            yc, xc = sum(ys_) / len(ys_), min(xs_)
            t_ = re.sub(r"[^a-z0-9]", "", x[1].lower())
            if not t_:
                continue
            if yc < 0.21 * H_:
                testa.append(t_)
            elif yc < 0.9 * H_ and xc < 0.72 * W_ and len(t_) > 6:
                corpo.add(t_)
        return "".join(testa), corpo
    info = [_testa_corpo(p_) for p_ in pagine]
    tenere = [True] * len(pagine)
    ult = None
    for i, p_ in enumerate(pagine):
        if p_[2] in ("C", "T", "M", "COMPITI", "Z") or p_[5] or not info[i][1] or not info[i][0]:
            ult = None; continue
        stesso = lambda j: 0 <= j < len(pagine) and pagine[j][2] not in ("C", "T", "M", "COMPITI", "Z") and not pagine[j][5] \
            and info[j][0] and difflib.SequenceMatcher(None, info[j][0], info[i][0]).ratio() > 0.9
        visto = set(info[ult][1]) if ult is not None and stesso(ult) else set()
        dopo = info[i + 1][1] if stesso(i + 1) else set()
        def coperta(w, insieme):
            return any(w == v or (len(w) > 12 and (w in v or v in w)) or difflib.SequenceMatcher(None, w, v).ratio() > 0.9 for v in insieme)
        if (visto or dopo) and all(coperta(w, visto | dopo) for w in info[i][1]):
            tenere[i] = False
            print("   card già viste (stessa slide):", p_[3])
            continue
        ult = i
    pagine = [p_ for i, p_ in enumerate(pagine) if tenere[i]]
    # copertina: sempre disegnata con la grafica delle copertine del video (materia esatta + titolo + argomenti)
    tit_arg = [x["titolo"] for x in json.load(open(a.scheda))["argomenti"]] if a.scheda else []
    cim = copertina_disegnata(fs, a.materia, a.titolo, tit_arg)
    pagine = [p_ for p_ in pagine if p_[2] != "C"]
    pagine.insert(0, (cim, ocr_pagina(ocr, cim), "C", "COPERTINA", "", False))
    # pagine che ripetono la copertina del video (titolo della lezione + elenco degli argomenti, senza altro): via
    tt_ = re.sub(r"[^a-z0-9]", "", a.titolo.lower())
    ok_ = [pagine[0]]
    for p_ in pagine[1:]:
        if p_[2] not in ("T",) and tt_ and tt_ in p_[4] and sum(1 for x in tit_arg if re.sub(r"[^a-z0-9]", "", x.lower()) in p_[4]) >= max(2, len(tit_arg) - 1):
            print("   tolta pagina uguale alla copertina:", p_[3]); continue
        ok_.append(p_)
    pagine = ok_

    # indice: i titoli degli argomenti sono le schede T (testo OCR della scheda)
    arg = []
    for i, (im, r, ty, k, _n, anc) in enumerate(pagine):
        if ty == "T" or anc:
            arg.append((i, titolo_scheda(r)))

    if a.scheda:
        tit = [x["titolo"] for x in json.load(open(a.scheda))["argomenti"]]
        if len(tit) == len(arg):
            arg = [(i, tit[j]) for j, (i, _) in enumerate(arg)]
    titolo_di = dict(arg)

    # la dispensa ha tutto tranne le mappe; le mappe (tutte quelle del video, intere) vanno nel PDF a parte
    dispensa = [p for p in pagine if p[2] != "M"]
    mappe, voci_mappe = [], []
    for tm, imm, rr in trova_mappe(fs, ocr, a.video, a.lavoro):
        titolo_m = titolo_mappa(rr, imm)
        big = mappa_grande(imm)
        rb = ocr_pagina(ocr, big) if big is not imm else rr
        mappe.append((big, rb, "M", "MAPPA", "", False))
        voci_mappe.append((titolo_m, len(mappe) - 1))
    pos_disp = {id(p): max(n - 1, 0) for n, p in enumerate(dispensa)}   # posizione nel corpo (la copertina è la 0)
    voci_disp = [(titolo_di[i], pos_disp[id(pagine[i])]) for i, _ in arg if id(pagine[i]) in pos_disp]

    cop = pagine[0]
    while True:      # sotto i 30 MB: se serve si abbassa un poco la qualità JPEG (mai sotto 70)
        scrivi(a.out, a, cop, dispensa[1:], "Argomenti", voci_disp, None)
        if os.path.getsize(a.out) < 28.5e6 or JPG_Q <= 70:
            break
        JPG_Q -= 6
        print("   troppo pesante: qualità JPEG", JPG_Q)
    if a.mappe_out and not mappe:
        print("nessuna mappa: PDF MAPPE non scritto")
    elif a.mappe_out:
        scrivi(a.mappe_out, a, cop, mappe, "Mappe", [(t, n) for t, n in voci_mappe], "MAPPE")


ORDINALI = ["Prima", "Seconda", "Terza", "Quarta", "Quinta", "Sesta", "Settima", "Ottava", "Nona", "Decima",
            "Undicesima", "Dodicesima"]


def scrivi(out, a, cop, corpo, nome_indice, voci, etichetta):
    voci = [v for v in voci if 0 <= v[1] < len(corpo)]
    if etichetta:     # indice delle mappe: titoli uguali numerati a parole (mai «lezione N»)
        from collections import Counter
        cnt = Counter(t for t, _ in voci); k_ = Counter()
        nv = []
        for t, n in voci:
            if cnt[t] > 1:
                k_[t] += 1
                t = "%s mappa%s" % (ORDINALI[min(k_[t] - 1, 11)], "" if t == "Mappa della lezione" else ": " + t) if t == "Mappa della lezione" else "%s (%s)" % (t, ORDINALI[min(k_[t] - 1, 11)].lower())
                t = t.replace("mappa", "mappa della lezione", 1) if t.endswith("mappa") else t
            nv.append((t, n))
        voci = nv    # voci senza pagina non si possono collegare
    c = canvas.Canvas(out, pagesize=(A4W, A4H))
    c.setTitle("%s · %s%s" % (a.materia, a.titolo, " · MAPPE" if etichetta else ""))
    c.setAuthor("Centro Studi Telesio"); c.setSubject(a.materia)

    def schermata(p, num):
        im, righe = p[0], p[1]
        x0, y0 = MARG, (A4H - SH) / 2 + 4 * mm
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=JPG_Q, optimize=True, subsampling=0); buf.seek(0)
        c.drawImage(ImageReader(buf), x0, y0, SW, SH)
        c.saveState()
        testo_invisibile(c, righe, x0, y0, SW, SH, im.width, im.height)
        c.restoreState()
        piede(c, a.materia, num)
        return x0, y0

    x0, y0 = schermata(cop, 1)
    if etichetta:   # scritta «MAPPE» sulla copertina, nella zona libera in alto a destra (dove non c'è niente)
        scuro = float(np.asarray(cop[0].convert("L").resize((32, 18))).mean()) < 120
        fnt = FONT_TITOLI
        c.setFillColorRGB(*((1, 0.9, 0) if scuro else BLU)); c.setFont(fnt, 54)
        xr = x0 + SW * 1840 / 1920
        yb = y0 + SH - SH * 820 / (1080 - CROP_BASSO)     # a destra del riquadro degli argomenti (zona sempre libera)
        c.drawRightString(xr, yb, etichetta)
        c.setFillColorRGB(*BLU)      # sottolineatura blu (una barra gialla qui sembrerebbe la fascia del docente)
        c.rect(xr - 14 * mm, yb - 5 * mm, 14 * mm, 1.6 * mm, stroke=0, fill=1)
    c.bookmarkPage("p1"); c.addOutlineEntry("Copertina", "p1", 0)
    c.showPage()
    c.setFillColorRGB(*BLU); c.setFont(FONT_TITOLI, 30)
    c.drawString(MARG, A4H - MARG - 12 * mm, nome_indice)
    c.setStrokeColorRGB(1, 0.9, 0); c.setLineWidth(2.5)
    c.line(MARG, A4H - MARG - 17 * mm, MARG + 40 * mm, A4H - MARG - 17 * mm)
    y = A4H - MARG - 36 * mm
    for j, (txt, pos) in enumerate(voci):
        num = pos + 3      # copertina = 1, indice = 2, il corpo comincia a pagina 3
        c.setFillColorRGB(*BLU); c.setFont(FB, 16)
        c.drawString(MARG, y, "%d" % (j + 1))
        c.setFillColorRGB(*BLU_NOTTE); c.setFont(FR, 16)
        c.drawString(MARG + 10 * mm, y, txt)
        c.setFont(FB, 16)
        c.drawRightString(A4W - MARG, y, "pagina %d" % num)
        c.linkRect("", "voce%d" % j, (MARG, y - 3 * mm, A4W - MARG, y + 7 * mm), relative=0)
        c.setStrokeColorRGB(0.85, 0.88, 0.93); c.setLineWidth(0.5)
        c.line(MARG, y - 4 * mm, A4W - MARG, y - 4 * mm)
        y -= 14 * mm
    piede(c, a.materia, 2)
    c.bookmarkPage("p2"); c.addOutlineEntry(nome_indice, "p2", 0)
    c.showPage()
    ancore = {}
    for j, (_, pos) in enumerate(voci):
        ancore.setdefault(pos, []).append(j)
    for q, p in enumerate(corpo):
        pos = q   # posizione 0-based nel corpo
        for j in ancore.get(pos, []):
            c.bookmarkPage("voce%d" % j); c.addOutlineEntry(voci[j][0], "voce%d" % j, 0)
        schermata(p, q + 3)
        c.showPage()
    c.save()
    print("scritto", out, os.path.getsize(out) // 1024, "KB,", len(corpo) + 2, "pagine")


if __name__ == "__main__":
    main()
