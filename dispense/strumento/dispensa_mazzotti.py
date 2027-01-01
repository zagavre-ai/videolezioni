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
    return None       # nessuna copertina nel video (es. Parte 2 che comincia col ripasso): si disegna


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
    return None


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
    def cambio_slide(i):
        if float(np.abs(b(i) - b(i - 1)).mean()) > EPS_CAMBIO:
            return True
        p = c(i - 1); tot = p.sum(); q = c(i)
        if tot > 240 and (p & ~q).sum() / tot > 0.3:     # il contenuto di prima è sparito
            return True
        # una sola card cambia (es. sotto un'immagine): si guarda zona per zona (griglia 4x4)
        for ys in range(0, 152, 38):
            for xs in range(0, 284, 71):
                pc = p[ys:ys + 38, xs:xs + 71]; n_ = pc.sum()
                if n_ > 120 and (pc & ~q[ys:ys + 38, xs:xs + 71]).sum() / n_ > 0.45:
                    return True
        return False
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
                else:
                    start = i if i < z else start
    # scarta doppioni quasi identici (si confronta solo la parte sinistra: il docente si muove)
    ris, prev = [], None
    for t, ty, k in scelte:
        if ty == "TI":
            ris.append((None, ty, k)); continue
        t = max(0, min(n - 1, t))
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
    bianche = des.min(1) > 240
    a[y0:y1, x0:x1][bianche] = 255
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
                usati.update((i, k))
                x0, x1, y0, y1 = t["x0"], t["x1"], t["y0"], bo["y1"]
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
        if h >= 40 and w >= 200 and gi[sl].mean() > 0.6:
            # card intera riempita di giallo (card «in corso» su fondo scuro): diventa come le altre card
            # (fondo chiaro), il testo scuro resta
            ya, yb, xa, xb = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
            intorno = np.concatenate([a[max(ya - 8, 0):ya - 3, xa:xb].reshape(-1, 3), a[yb + 3:yb + 8, xa:xb].reshape(-1, 3)])
            scuro_ = len(intorno) and np.median(intorno, axis=0).mean() < 128
            if len(intorno):
                box = a[sl]
                d = np.clip((Y.mean() - box.mean(2)) / (Y.mean() - 25.0), 0, 1)[..., None]
                giallo_px = (box[..., 0] > 150) & (box[..., 2] < 150) & (box[..., 0] - box[..., 2] > 60)
                # come le altre card: chiara su fondo scuro; su fondo chiaro l'azzurro delle card vicine
                card = np.array((236, 238, 243) if scuro_ else (207, 228, 247), np.float32)
                nuovo = card * (1 - d) + np.array((11, 21, 48), np.float32) * d
                a[sl] = np.where((giallo_px | (d[..., 0] > 0.05))[..., None], nuovo, box)
                continue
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
        # dipinti e foto grandi anche con zone chiare (cieli): blocchi pieni di non-bianco, grandi e compatti
        from scipy import ndimage as _nd
        nb = _nd.binary_closing(reg.min(2) < 240, np.ones((9, 9), bool))
        lab_, n_ = _nd.label(nb)
        for i_, sl in enumerate(_nd.find_objects(lab_), 1):
            if sl is None:
                continue
            h_, w_ = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
            if h_ > 120 and w_ > 120 and (lab_[sl] == i_).mean() > 0.6:
                foto[sl] |= lab_[sl] == i_
    if chiaro:
        full = np.asarray(im).astype(np.float32)
        full = card_accesa_come_le_altre(full)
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
        bordo = binary_opening(gtxt, np.ones((1, 120), bool)) | (binary_opening(gtxt, np.ones((24, 1), bool)) & ~largo)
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
            if 16 <= h_ <= 48 and 16 <= w_ <= 48 and abs(h_ - w_) <= 8:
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
    sh(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", video, "-frames:v", "1", dest])
    return Image.open(dest).convert("RGB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True); ap.add_argument("--timeline", required=True)
    ap.add_argument("--materia", required=True); ap.add_argument("--titolo", required=True)
    ap.add_argument("--out", required=True); ap.add_argument("--lavoro", default="lavoro_dispensa")
    ap.add_argument("--scheda", help="scheda_pubblicazione_ParteN.json: titoli esatti degli argomenti")
    ap.add_argument("--mappe-out", help="PDF delle mappe (copertina MAPPE, indice, una mappa per pagina)")
    ap.add_argument("--togli-docente", default=None,
                    help="x0,y0,x1,y1 (px a 1920x1080); se manca lo trova da sola (tondo o 4:3 + fascia)")
    ap.add_argument("--solo-elenco", action="store_true", help="scrive solo l'elenco delle schermate")
    a = ap.parse_args()
    a.togli_docente = tuple(int(v) for v in a.togli_docente.split(",")) if a.togli_docente else None

    tl = json.load(open(a.timeline))
    fs = estrai_1fps(a.video, a.lavoro + "/f1")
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
    global CROP_BASSO, SH
    CROP_BASSO = 0          # schermata intera (277x156 mm): il piè di pagina del video si cancella, non si taglia
    SH = SW * 1080 / 1920
    # argomenti: titolo di ogni sezione T -> pagina
    pagine = []   # (img, righe_ocr, tipo, chiave)
    os.makedirs(a.lavoro + "/hi", exist_ok=True)
    from PIL import ImageDraw
    def da_scartare(testo):
        t = testo.replace("’", "'")
        tn = re.sub(r"\s+", "", t).replace("8o%", "80%").replace("8o %", "80%")
        return (("domande" in t and ("80%" in t or "80 %" in t)) or "verificafinale" in tn or "almenol'80" in tn or "percontinuarealmeno" in tn
                or "tutti i contenuti riprodotti" in t or t.strip().startswith("grazie") or " grazie " in " " + t[:25] + " ")
    def prepara(raw, ty, normalizza):
        im = raw.copy()
        if normalizza and ty not in ("C", "T", "M"):
            im = card_uguali(im)
        rq = a.togli_docente or riquadro_docente(im)   # il docente non compare MAI (regola di Sara)
        if rq:
            im = togli_docente(im, rq)
        im = togli_piede(im)
        if im.width > JPG_W:
            im = im.resize((JPG_W, round(JPG_W * im.height / im.width)), Image.LANCZOS)
        return im
    ancora = False
    ultima_picc = None
    for t, ty, k in sc:
        if ty == "TI":
            ancora = True; continue
        raw = None; riserva = None
        for dt in ((0, 1, 2, 3, 4, 5, 6, 8, 10) if ty == "C" else (0, 0.5, 1, -0.5, 1.5, -1, 2, 2.5, 3, 3.5, -1.5) if ty == "T" else (0, -1, -2, 1, -3, 2)):     # se sbiadita o vuota, un secondo vicino
            tt = max(0.0, t + dt)
            r_ = frame_alta(a.video, tt, "%s/hi/%07.2f.png" % (a.lavoro, tt))
            if not fermo(fs, tt) and riserva is not None:
                continue        # in movimento e c'è già una riserva: inutile preparare la pagina
            if difetto(prepara(r_, "C", False)) is not None:
                continue
            if ty == "T":       # scheda di titolo: blu notte pieno, mai mentre sfuma sulla slide (col docente sotto)
                x_ = np.asarray(r_.convert("RGB").resize((240, 135)), dtype=np.int16)
                bl = (x_[..., 2] - x_[..., 0] > 0.4 * x_[..., 2]) & (x_[..., 2] > 35)    # blu saturo (notte o acceso)
                if bl.mean() < 0.5:
                    continue
            pr = prepara(r_, ty, True)
            if ty not in ("C", "T", "M") and difetto(pr) is not None:
                continue
            if fermo(fs, tt):        # anche la copertina: mai mentre sfuma
                raw = r_; t = tt; pronta = pr; break
            if riserva is None:
                riserva = (r_, tt, pr)
        if raw is None and riserva is not None:      # animazione che non si ferma mai: il primo fotogramma pulito
            raw, t, pronta = riserva
        if raw is None:
            if ty == "T":
                ancora = True       # il segnalibro dell'argomento va sulla pagina dopo
            print("   scartata (vuota/sbiadita):", k, t); continue
        im = pronta
        # doppione evidente (stessa immagine della pagina prima): si scarta senza OCR (che è la parte lenta)
        picc = np.asarray(im.convert("L").resize((192, 108)), dtype=np.float32)
        if pagine and ty not in ("T", "C", "M") and pagine[-1][2] not in ("C",) and ultima_picc is not None \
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
        if re.search(r"\bprof\.?(ssa)?\b|mazzotti", testo):
            # nome del docente ancora leggibile (fotogramma in dissolvenza col riquadro sbiadito): pagina scartata
            print("   scartata (nome del docente visibile, dissolvenza):", k, t); continue
        nero = (np.asarray(raw.convert("RGB").resize((192, 108))).max(2) < 22).mean()
        if ty not in ("C",) and nero > 0.6:
            print("   scartata (sigla, fondo nero):", k, t); continue
        if ty not in ("C", "T") and da_scartare(testo):
            print("   scartata (quiz/verifica/grazie):", k, t); continue
        tns = re.sub(r"\s+", "", testo)   # M2: l'OCR a volte attacca le parole («concettocentrale»)
        if ty != "M" and ("concettocentrale" in tns or ("dateesequenze" in tns and "esempieopere" in tns)
                          or "mappadelprofessore" in tns or "mappadellalezione" in tns):     # mappa riconosciuta dalla legenda
            ty = "M"
            im = prepara(raw, ty, False); righe = ocr_pagina(ocr, im)
        norm = re.sub(r"[^a-z0-9]", "", testo)
        if pagine and ty not in ("T", "C") and norm and difflib.SequenceMatcher(None, norm, pagine[-1][4]).ratio() >= 0.93:
            print("   doppione:", k, t); continue
        if ancora and ty not in ("T", "C"):
            ty_ancora, ancora = True, False
        else:
            ty_ancora = False
        pagine.append((im, righe, ty, k, norm, ty_ancora)); ultima_picc = picc
        print("  ", k, t, ty, len(righe), "righe", flush=True)

    # card che si accendono una alla volta (o compaiono una alla volta): UNA pagina per slide, quella con tutte
    # le card. Se il testo di una pagina è quasi tutto contenuto nella pagina dopo (stesso pezzo), si tiene solo
    # quella dopo (Sara: «card tutte uguali», niente pagine ripetute per ogni card accesa).
    def _righe(r):
        return {re.sub(r"[^a-z0-9]", "", x[1].lower()) for x in r if len(re.sub(r"[^a-z0-9]", "", x[1].lower())) >= 4}
    def _dentro(A, B):
        return sum(1 for x in A if x in B or any((x in y or y in x) for y in B if min(len(x), len(y)) >= 6))
    tolte, cambiato = 0, True
    while cambiato:          # si ripete finché non resta niente da togliere (schermate che si alternano)
        cambiato = False
        ok_ = []
        q = 0
        while q < len(pagine):
            p_ = pagine[q]
            if q + 1 < len(pagine) and p_[2] not in ("T", "C", "M") and pagine[q + 1][2] not in ("T", "C", "M"):
                A, B = _righe(p_[1]), _righe(pagine[q + 1][1])
                if A and _dentro(A, B) >= 0.85 * len(A) and not pagine[q + 1][5]:
                    if p_[5]:       # era la prima pagina dell'argomento: il segnalibro passa alla pagina dopo
                        pagine[q + 1] = pagine[q + 1][:5] + (True,)
                    tolte += 1; cambiato = True; q += 1; continue
                if B and _dentro(B, A) >= 0.85 * len(B) and not pagine[q + 1][5]:
                    ok_.append(p_); tolte += 1; cambiato = True; q += 2; continue    # la dopo è contenuta in questa
            ok_.append(p_); q += 1
        pagine = ok_
    # pagine che ripetono la copertina (copertina che si costruisce o sfuma, prima o dopo): via
    cop_ = next((p_ for p_ in pagine if p_[2] == "C"), None)
    if cop_ is not None:
        C_ = _righe(cop_[1]); ok_ = []
        for p_ in pagine:
            A = _righe(p_[1])
            if p_ is not cop_ and p_[2] not in ("T", "M") and A and C_ and _dentro(A, C_) >= 0.85 * len(A):
                tolte += 1
                if p_[5]:
                    pass
                continue
            ok_.append(p_)
        pagine = ok_
    if tolte:
        print("   pagine tolte perché contenute nella pagina vicina (card accese una alla volta):", tolte)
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
    # la copertina va per prima anche se prima c'è lo spiegone
    ci = next((i for i, p_ in enumerate(pagine) if p_[2] == "C"), None)
    if ci:
        pagine.insert(0, pagine.pop(ci))
    elif ci is None:
        # il video non ha una copertina: la si disegna con la grafica delle copertine dei video
        # (logo preso da una schermata del video, materia · VIDEOLEZIONE, titolo, argomenti)
        tit_arg = [x["titolo"] for x in json.load(open(a.scheda))["argomenti"]] if a.scheda else []
        imc = copertina_disegnata(fs, a.materia, a.titolo, tit_arg)
        pagine.insert(0, (imc, ocr_pagina(ocr, imc), "C", "COPERTINA", "", False))
        print("   copertina disegnata (il video non ne ha una)")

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

    # le mappe vanno in un PDF a parte; la dispensa ha tutto il resto
    corrente, voci_mappe, mappe = "", [], []
    dispensa = []
    for i, p in enumerate(pagine):
        ty, k = p[2], p[3]
        if ty == "T" or p[5]:
            corrente = titolo_di.get(i, "")
        if ty == "M" or k.startswith("MAPFIN"):
            x_ = np.asarray(p[0].convert("RGB").resize((320, 180)), dtype=np.int16)
            mx_, mn_ = x_.max(2), x_.min(2)
            bianco_ = (mn_ > 235).mean(); pastello_ = ((mx_ - mn_ > 18) & (mn_ > 150)).mean()
            if bianco_ < 0.3:
                print("   mappa scartata (in dissolvenza)"); continue
            if pastello_ < 0.03:
                dispensa.append(p); continue      # non è una mappa (es. «Ricapitolando»): resta in dispensa
        if (ty == "M" or k.startswith("MAPFIN")) and len(_parole(p[1])) < 3:
            dispensa.append(p)          # scheda di apertura «Mappa concettuale…» senza riquadri: resta in dispensa
        elif ty == "M" or k.startswith("MAPFIN"):
            mappe.append(p)
            voci_mappe.append(("Mappa della lezione" if k.startswith("MAPFIN") else corrente, len(mappe) - 1))
        else:
            dispensa.append(p)
    # una mappa costruita a tappe (con altre schermate in mezzo): nel PDF MAPPE resta solo la tappa completa
    tieni = []
    for q, p_ in enumerate(mappe):
        w0 = _parole(p_[1])
        if any(len(w0 & _parole(m[1])) >= 0.7 * len(w0) and len(_parole(m[1])) > len(w0) for m in mappe[q + 1:]):
            continue
        tieni.append(q)
    # la stessa mappa ripetuta più avanti (ripasso finale): resta una volta sola, la prima
    t2 = []
    for q in tieni:
        w0 = _parole(mappe[q][1])
        if any(len(w0 & _parole(mappe[r][1])) >= 0.85 * max(len(w0), 1) for r in t2):
            continue
        t2.append(q)
    tieni = t2
    voci_mappe = [(voci_mappe[q][0] or "Ripasso della Parte precedente", n_) for n_, q in enumerate(tieni)]
    mappe = [mappe[q] for q in tieni]
    if sum(1 for v in voci_mappe if v[0] == "Mappa della lezione") > 1:
        j_ = 0
        for i_, v in enumerate(voci_mappe):
            if v[0] == "Mappa della lezione":
                j_ += 1
                ordn = ["Prima", "Seconda", "Terza", "Quarta", "Quinta", "Sesta", "Settima", "Ottava", "Nona", "Decima", "Undicesima", "Dodicesima"][min(j_ - 1, 11)]
                voci_mappe[i_] = ("%s mappa della lezione" % ordn, v[1])    # mai «lezione N»
    pos_disp = {id(p): max(n - 1, 0) for n, p in enumerate(dispensa)}   # posizione nel corpo (la copertina è la 0)
    voci_disp = [(titolo_di[i], pos_disp[id(pagine[i])]) for i, _ in arg if id(pagine[i]) in pos_disp]

    cop = pagine[0]
    global JPG_Q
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


def scrivi(out, a, cop, corpo, nome_indice, voci, etichetta):
    voci = [v for v in voci if 0 <= v[1] < len(corpo)]    # voci senza pagina non si possono collegare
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
        num = pos + 2      # copertina = 1, indice = 2, poi le pagine del corpo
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
