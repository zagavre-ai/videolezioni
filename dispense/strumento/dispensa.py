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
import re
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
JPG_W = 1920                 # risoluzione del video: non si ingrandisce (sarebbe solo più sfocato)
BLU, BLU_NOTTE = (0x20/255, 0x60/255, 0xAF/255), (0x0B/255, 0x15/255, 0x30/255)

SALTA = {"SIGLAFIN", "COMPITI_INTRO", "QV", "COVER", "D0"}
ALIAS = {"MAPF": "MAPFIN", "COMP": "COMPITI", "GL": "GLOSS", "RF": "RIPFIN", "SIGLAF": "SIGLAFIN", "CI": "COMPITI_INTRO", "VE": "QV",
         "VER": "QV", "SF": "SIGLAFIN", "FIN": "SIGLAFIN", "SIGLA_FIN": "SIGLAFIN", "FP": "SIGLAFIN", "COI": "COMPITI_INTRO", "CO": "COMPITI",
         "G": "GLOSS", "MF": "MAPFIN", "V": "QV", "CH": "SIGLAFIN"}   # QV = verifica finale: i quiz non vanno in dispensa
NOMI = {"T": "Titolo", "D": "Lezione", "A": "Approfondimento", "M": "Mappa", "R": "Ripasso", "Q": "Quiz"}
EPS_CAMBIO = 5.0     # differenza media (0-255) sulla fascia del titolo = cambio di slide
FONT_DIR_CAND = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]


def sh(cmd):
    return subprocess.run(cmd, check=True, capture_output=True)


def estrai_1fps(video, d):
    os.makedirs(d, exist_ok=True)
    if not glob.glob(d + "/*.jpg"):
        sh(["ffmpeg", "-v", "error", "-skip_loop_filter", "all", "-flags2", "+fast", "-i", video, "-vf", "fps=1,scale=1920:1080", "-q:v", "3", d + "/%05d.jpg"])
    return sorted(glob.glob(d + "/*.jpg"))


def banda_titolo(path):
    # fascia alta della schermata (titolo), senza il tondo del docente: serve a vedere i cambi di slide
    im = Image.open(path).convert("L").crop((0, 30, 1500, 190)).resize((150, 16))
    return np.asarray(im, dtype=np.float32)


def tipo(k):
    return k.rstrip("0123456789")


def trova_copertina(fs):
    """Timeline senza chiave COPERTINA: la prima schermata dopo la sigla con «VIDEOLEZIONE» (OCR)."""
    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR()
    for t in range(10, min(80, len(fs) - 1), 2):
        res, _ = ocr(np.asarray(Image.open(fs[t]).convert("RGB")))
        if res and any("VIDEOLEZIONE" in x[1].upper().replace(" ", "") for x in res):
            return t + 1.0
    return 20.0


def scheda_titolo(fs, i0, i1):
    """La scheda di titolo (blu scuro) tra i0 e i1: il secondo più scuro e fermo."""
    n = len(fs)
    def g(i):
        return np.asarray(Image.open(fs[min(max(i, 0), n - 1)]).convert("L").resize((96, 54)), dtype=np.float32)
    cand = []
    for i in range(i0, i1 + 1):
        m = float(g(i).mean())
        mov = float(np.abs(g(i) - g(i - 1)).mean() + np.abs(g(i) - g(i + 1)).mean())
        cand.append((m + 6 * mov, i))
    return min(cand)[1]


def piena_luce(fs, i0, i1):
    """C1: la schermata completa a piena luminosità (non attenuata, non in dissolvenza): tra i0 e i1 il secondo
    fermo con il testo più luminoso/contrastato."""
    n = len(fs)
    i0, i1 = max(0, min(i0, n - 1)), max(0, min(i1, n - 1))
    if i1 <= i0:
        return i1
    def g(i):
        return np.asarray(Image.open(fs[min(max(i, 0), n - 1)]).convert("L").crop((0, 150, COL_X, 1000)).resize((240, 128)), dtype=np.float32)
    best, bs = i1, -1e9
    for i in range(i0, i1 + 1):
        x = g(i)
        mov = float(np.abs(x - g(i - 1)).mean() + np.abs(x - g(i + 1)).mean())
        sc = float(np.percentile(x, 99.5)) + x.std() - 8 * mov
        if sc > bs:
            best, bs = i, sc
    return best


def stabile(fs, i0, i1):
    """Il secondo più fermo tra i0 e i1 (fuori dalle dissolvenze)."""
    n = len(fs)
    def g(i):
        return np.asarray(Image.open(fs[min(max(i, 0), n - 1)]).convert("L").resize((96, 54)), dtype=np.float32)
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
        a = np.asarray(Image.open(fs[int(len(fs) * fr)]).convert("L")).astype(int)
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
        if re.match(r"^(MP|MAP)\d+$", k):     # mappe con chiave MPn / MAPn (C1, 31/12): sono mappe come Mn
            k = "M" + re.sub(r"\D", "", k)
        if isinstance(x, (int, float)):
            dur = float(x)
        else:
            fine = float(tl[q + 1][1]) if q + 1 < len(tl) else float(n)
            dur = fine - st
        ris.append((k, st, dur))
    # C1 (01/01): alcune timeline hanno solo i segnaposto (titoli, quiz, mappe) e non i pezzi della docente:
    # i buchi più lunghi di 8 s diventano pezzi D, così nessuna parte del video resta fuori.
    piena = []
    for i, (k, st, dur) in enumerate(ris):
        piena.append((k, st, dur))
        prossimo = ris[i + 1][1] if i + 1 < len(ris) else None
        if prossimo is not None and prossimo - (st + dur) > 8:
            piena.append(("D%d" % (800 + i), st + dur, prossimo - (st + dur)))
    return piena


def contenuto(path):
    """Maschera piccola del contenuto (non sfondo) della parte sinistra, per vedere se sparisce roba."""
    im = np.asarray(Image.open(path).convert("L").crop((0, 200, COL_X, 1040)).resize((142, 84)), dtype=np.float32)
    bg = float(np.median(im))
    return np.abs(im - bg) > 25


def nitido(fs, tt, start):
    """Tra gli ultimi 4 fotogrammi di una schermata scarta quelli in dissolvenza (contrasto più basso)."""
    js = list(range(max(int(start), int(tt) - 3), int(tt) + 1))
    if len(js) < 2:
        return tt
    sd = {}
    for j in js:
        sd[j] = float(np.asarray(Image.open(fs[j]).convert("L").crop((0, 200, COL_X, 1040)).resize((192, 112)), dtype=np.float32).std())
    mx = max(sd.values())
    buoni = [j for j in js if sd[j] >= 0.93 * mx]
    return max(buoni)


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
        p = c(i - 1); tot = p.sum()
        return tot > 60 and (p & ~c(i)).sum() / tot > 0.3     # il contenuto di prima è sparito
    scelte = []
    ha_cop = any(k == "COPERTINA" for k, _, _ in tl)
    for k, s, dur in tl:
        if k in SALTA:
            continue
        t = tipo(k)
        a, z = int(s), min(int(s + dur), n - 1)
        da = a
        if k == "COPERTINA":
            scelte.append((a + 1.5, "C", k))    # copertina: prima che compaia l'elenco degli argomenti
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
        if k == "COMPITI":     # C1: i compiti compaiono uno alla volta nello stesso riquadro: un fotogramma ogni 3 s,
            for i in range(a + 3, z + 1, 3):    # poi i doppioni si tolgono col testo
                scelte.append((i, "COMPITI", k))
            continue
        if t in ("R", "RIP", "RP", "PILL"):   # C1: ripasso di un argomento: una pagina, a schermata completa
            scelte.append((piena_luce(fs, a + int(dur * 0.4), z - 1), "R", k)); continue
        # glossario e ripasso finale possono avere più schermate: si scansionano (una pagina per schermata completa)
        if k in ("MAPFIN",) or (t == "M" and dur < 90):   # mappa: ultima immagine intera
            scelte.append((max(a, z - 2), t, k)); continue
        # una schermata per slide (l'ultima prima del cambio)
        start = da
        for i in range(da + 1, z + 1):
            cambio = i == z or cambio_slide(i)
            if cambio:
                fine = i - 1 if i < z else z - 1
                tt = min(fine, i - 2 if i < z else z - 1)   # 1,2 s prima, fuori dalla dissolvenza
                if tt - start >= 3:
                    scelte.append((nitido(fs, max(tt, start), start), t if k not in ("GLOSS", "RIPFIN", "COMPITI", "QV") else k, k))
                    start = i
                elif i == z and not any(x[2] == k and x[0] is not None and x[0] >= start for x in scelte):
                    scelte.append((max(start, z - 2), t, k))
                else:
                    start = i if i < z else start
    # scarta doppioni quasi identici (si confronta solo la parte sinistra: il docente si muove)
    ris, prev = [], None
    for t, ty, k in scelte:
        if ty == "TI":
            ris.append((None, ty, k)); continue
        t = max(0, min(n - 1, t))
        im = np.asarray(Image.open(fs[int(t)]).convert("L").crop((0, 0, 1400, 1040)).resize((96, 54)), dtype=np.float32)
        if prev is not None and ty != "COMPITI" and float(np.abs(im - prev).mean()) < 1.0:
            continue
        ris.append((t, ty, k)); prev = im
    return ris


COL_X = 1415   # la colonna destra (docente, fascia, parole chiave) comincia dopo questa x


def pagina_sbiadita(im):
    """True se la schermata è vuota o presa durante una dissolvenza (grigia, slavata)."""
    a = np.asarray(im.convert("RGB").resize((384, 216)), dtype=np.float32)
    lum = a.mean(2)
    if lum.std() < 6:
        return True
    c = lum[30:190, 20:270]
    if lum.mean() < 100 and np.percentile(c, 99.9) < 140:     # dissolvenza verso il blu: niente testo chiaro (C1, da M2)
        return True
    sat = (a.max(2) - a.min(2)).mean()
    return bool(100 < lum.mean() < 225 and (lum > 235).mean() < 0.30 and sat < 10)


def _riquadro_da_foto(a):
    zona = a[100:520, 1480:1900]
    scuro = (zona.mean(2) < 110).mean(1) > 0.25
    run = best = 0; fine = -1
    for i, v in enumerate(scuro):
        run = run + 1 if v else 0
        if run > best:
            best, fine = run, i
    if best < 110 or fine - best + 1 > 230:
        return None
    ini = fine - best + 1
    f = zona[ini:fine + 1]
    r_, g_, b_ = f[..., 0], f[..., 1], f[..., 2]
    pelle = ((r_ > 110) & (g_ > 60) & (b_ > 40) & (r_ > g_) & (g_ > b_) & ((r_ - g_) > 12) & ((r_ - g_) < 75) & ((g_ - b_) < 55) & ((r_ - b_) > 25)).sum()
    if pelle < 300:
        return None
    # estendo a tutto il riquadro (foto + etichetta col nome): righe «piene» contigue attorno alla foto
    piena = (np.abs(a[100:620, 1500:1830] - 255).sum(2) > 24).mean(1) > 0.5
    u = d_ = (ini + fine) // 2
    while u > 0 and piena[max(u - 3, 0):u + 1].any():
        u -= 1
    while d_ < len(piena) - 1 and piena[d_:d_ + 4].any():
        d_ += 1
    return (COL_X, 100 + max(u, 0) - 8, 1920, 100 + d_ + 14)


def riquadro_docente(im):
    """Trova riquadro/tondo del docente + fascia gialla col nome: il primo blocco della colonna destra
    che contiene una grande fascia gialla. Se non c'è (altre schermate) non tocca niente."""
    a = np.asarray(im.convert("RGB")).astype(np.int16)
    scura = a[100:760, COL_X:].mean() < 140
    ref = np.median(a[:, -6:-2], axis=1)[:, None, :] if scura else np.full((a.shape[0], 1, 3), 255, np.int16)   # fondo
    reg = (np.abs(a[:, COL_X:] - ref).sum(2) > 24)[100:760]
    righe = np.where(reg.any(1))[0]
    if len(righe) == 0:
        return None
    blocchi, ini, prec = [], righe[0], righe[0]
    for y in righe[1:]:
        if y > prec + 14:
            blocchi.append((ini, prec)); ini = y
        prec = y
    blocchi.append((ini, prec))
    while len(blocchi) > 1 and blocchi[0][1] - blocchi[0][0] < 20:     # filetto sotto l'intestazione
        blocchi = blocchi[1:]
    y0, y1 = blocchi[0]
    if y1 - y0 > 560 and y0 <= 330:      # il riquadro è attaccato ad altro contenuto: lo cerco dalla foto scura
        return _riquadro_da_foto(a)
    if y1 - y0 < 150 or y1 - y0 > 560 or y0 > 330:
        return None
    blk = a[100 + y0:100 + y1 + 1, COL_X:]
    gialli = ((blk[..., 0] > 225) & (blk[..., 1] > 195) & (blk[..., 2] < 90)).sum()
    lum = blk.mean(2)
    scuri = (lum < 110).sum()       # tondo / riquadro con la persona
    chiaro = float(ref.mean()) > 200
    r_, g_, b_ = blk[..., 0], blk[..., 1], blk[..., 2]
    pelle = ((r_ > 110) & (g_ > 60) & (b_ > 40) & (r_ > g_) & (g_ > b_) & ((r_ - g_) > 12) & ((r_ - g_) < 75) & ((g_ - b_) < 55) & ((r_ - b_) > 25)).sum()
    gial = (blk[..., 0] > 225) & (blk[..., 1] > 195) & (blk[..., 2] < 90)
    fascia = int((gial.sum(1) >= 150).sum()) >= 25      # fascia gialla piena col nome, non un'evidenziazione
    # etichetta col nome e nome della materia, centrati sotto il tondo: fanno parte del riquadro
    xs = np.where(reg[y0:y1 + 1].any(0))[0]
    cx = (xs.min() + xs.max()) / 2
    fine = y1
    for b0, b1 in (blocchi[1:3] if y1 - y0 < 330 else []):
        if b0 - fine > 60 or b1 - b0 > 170:
            break
        xb = np.where(reg[b0:b1 + 1].any(0))[0]
        if abs((xb.min() + xb.max()) / 2 - cx) > 60 or xb.max() - xb.min() < 110:
            break
        fine = b1
    tondo = chiaro and scuri >= 9000 and fine > y1 and (xs.max() - xs.min()) <= 470   # tondo scuro + etichetta sotto
    if not (fascia or tondo or (pelle >= 500 and (gialli >= 3000 or (chiaro and scuri >= 9000)))):
        return None
    return (COL_X, y0 + 100 - 8, 1920, fine + 100 + 8)


NOMI_DOCENTE = re.compile(r"prof|caputi|piera|mazzotti|giorgio", re.I)


def riquadro_da_ocr(im, ocr):
    """Se la forma geometrica non basta (tondo piccolo, sfondi illustrati): cerco col testo l'etichetta col
    nome («Prof.ssa Piera Caputi», «Giorgio Mazzotti») e tolgo tondo sopra e materia sotto."""
    cr = im.crop((1380, 90, 1920, 800))
    res, _ = ocr(np.asarray(cr))
    for box, txt, _sc in (res or []):
        if NOMI_DOCENTE.search(txt) and not txt.lower().startswith("la prof"):
            xs = [p[0] for p in box]; ys = [p[1] for p in box]
            cx = 1380 + (min(xs) + max(xs)) / 2
            top, bot = 90 + min(ys), 90 + max(ys)
            if not (150 < top < 800):
                continue
            return (int(max(cx - 150, 1380)), int(max(top - 205, 100)), int(min(cx + 150, 1920)), int(bot + 120))
    return None


def riquadro_etichetta(im, ocr):
    """Prima scelta per la Caputi: trovo l'etichetta «Prof.ssa Piera Caputi» col testo (OCR) e tolgo tondo e materia.
    Per Mazzotti (foto grande) si usa la forma del riquadro."""
    cr = im.crop((1380, 90, 1920, 800))
    res, _ = ocr(np.asarray(cr))
    for box, txt, _sc in (res or []):
        t = txt.lower()
        if ("caputi" in t or "piera" in t or t.startswith("prof.ssa") or t.startswith("prof ssa")):
            xs = [p[0] for p in box]; ys = [p[1] for p in box]
            cx = 1380 + (min(xs) + max(xs)) / 2
            top, bot = 90 + min(ys), 90 + max(ys)
            if 150 < top < 800:
                # il tondo può essere grande (fino a circa 2 volte l'originale): si cancella dalla riga sotto
                # l'intestazione fino alla materia sotto l'etichetta, in tutta la larghezza del tondo (C1, 31/12)
                return (int(max(cx - 215, 1380)), int(max(top - 420, 88)), int(min(cx + 215, 1920)), int(bot + 92))
    return None


def riempi_fondo(im, rq):
    """Cancella il rettangolo rq col colore di fondo della pagina (campionato sopra e sotto, sfumato):
    bianco sulle slide chiare, blu notte/gradiente sulle schede scure."""
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    x0, y0, x1, y1 = rq
    x1 = min(x1, a.shape[1]); y1 = min(y1, a.shape[0])
    if a[:, :1200].mean() > 200:   # slide chiara: bianco
        a[y0:y1, x0:x1] = 255
        return Image.fromarray(a.astype(np.uint8))
    sopra = a[max(y0 - 5, 0):max(y0 - 1, 1), x0:x1].mean(0) if y0 > 6 else None
    sotto = a[y1 + 2:y1 + 6, x0:x1].mean(0) if y1 + 6 < a.shape[0] else None
    if sopra is None and sotto is None:
        return im
    if sopra is None: sopra = sotto
    if sotto is None: sotto = sopra
    t = np.linspace(0, 1, y1 - y0)[:, None, None]
    a[y0:y1, x0:x1] = sopra[None] * (1 - t) + sotto[None] * t
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def togli_ombra_colonna(im, rq):
    """C1 (01/01): sulle slide chiare il tondo stava su un riquadro bianco con ombra grigia: dopo la cancellazione
    restava un rettangolo vuoto. Nella colonna destra, dall'alto del riquadro fino alla prima scritta scura sotto
    (le «Parole chiave»), i grigi chiari senza colore diventano bianchi."""
    a = np.asarray(im.convert("RGB")).astype(np.int16)
    if a[:, :1200].mean() <= 200:
        return im
    x0, y0, _, y1 = rq
    col = a[:, COL_X:]
    fine = min(a.shape[0], y1 + 260)
    for y in range(y1, fine):
        riga = col[y]
        if ((riga.mean(1) < 170) & ((riga.max(1) - riga.min(1)) > 0)).sum() > 3 or (riga.mean(1) < 120).sum() > 3:
            fine = y - 6; break
    z = col[max(y0 - 40, 80):fine]
    lum = z.mean(2); sat = z.max(2) - z.min(2)
    m = (lum > 185) & (sat < 22)
    z[m] = 255
    col[max(y0 - 40, 80):fine] = z
    a[:, COL_X:] = col
    return Image.fromarray(a.astype(np.uint8))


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
            if y - gr["y1"] <= 3 and abs(x0 - gr["x0"]) < 30 and abs(x1 - gr["x1"]) < 30:
                gr["y1"] = y; break
        else:
            gruppi.append({"y0": y, "y1": y, "x0": x0, "x1": x1})
    bg_card = np.array((247, 248, 251), np.float32); bordo = np.array((203, 210, 222), np.float32)
    usati = set()
    for i, t in enumerate(gruppi):
        for k, bo in enumerate(gruppi):
            if k <= i or i in usati or k in usati:
                continue
            if abs(t["x0"] - bo["x0"]) < 30 and abs(t["x1"] - bo["x1"]) < 30 and bo["y0"] - t["y1"] > 18:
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


def card_uguali(im):
    """Tutte le card leggibili allo stesso modo: scurisce il testo grigio delle card attenuate (fondo chiaro)
    o schiarisce quello delle card attenuate (fondo scuro) e toglie il giallo dell'evidenziazione."""
    a = np.asarray(im).astype(np.float32)
    H, W = a.shape[:2]
    # il riquadro del docente si tratta prima (poi viene cancellato): lo escludiamo
    rq = riquadro_docente(im)
    reg = a[200:, :].copy()
    mx, mn = reg.max(2), reg.min(2)
    giallo = (reg[..., 0] > 200) & (reg[..., 1] > 170) & (reg[..., 2] < 140) & (mx - mn > 80)
    lum = reg.mean(2)
    chiaro = float(np.median(lum)) > 150
    out = reg.copy()
    if chiaro:
        full = np.asarray(im).astype(np.float32)
        full = card_accesa_come_le_altre(full)
        reg = full[200:, :].copy(); out = reg.copy(); mx, mn = reg.max(2), reg.min(2)
        giallo = (reg[..., 0] > 200) & (reg[..., 1] > 170) & (reg[..., 2] < 140) & (mx - mn > 80)
        grigio = (mx - mn < 30) & (mx < 225)
        v = reg[..., 0]
        scuro = v * (v / 225.0) ** 1.6
        for ch in range(3):
            out[..., ch] = np.where(grigio, scuro, reg[..., ch])
        fill = (203, 210, 222)
    else:
        w = np.clip((lum - 70) / 60.0, 0, 1) * 0.85          # schiarisce il testo attenuato
        for ch in range(3):
            out[..., ch] = reg[..., ch] + (255 - reg[..., ch]) * w
        fill = (255, 255, 255)     # C1: su scheda scura il giallo è testo in evidenza, diventa bianco come le altre righe
        # C1: voci attenuate (glossario, ripassi: le voci già lette sono sbiadite) -> tutte a piena luce, come la voce
        # attiva: ogni scritta più chiara del fondo vicino diventa bianca. Dentro le immagini (riquadri chiari) niente.
        from scipy import ndimage as _nd
        pic = lum[::8, ::8]
        fondo = _nd.median_filter(pic, size=9)
        fondo = np.kron(fondo, np.ones((8, 8)))[:lum.shape[0], :lum.shape[1]]
        intorno = _nd.uniform_filter(lum, size=41)
        alfa = np.clip((lum - fondo - 18) / 45.0, 0, 1) * (intorno < 110)
        out = reg * (1 - alfa[..., None]) + 255 * alfa[..., None]
    if rq is not None:     # non toccare il riquadro del docente: sparisce comunque
        r0, r1 = max(rq[1] - 200, 0), max(rq[3] - 200, 0)
        out[r0:r1, rq[0]:] = reg[r0:r1, rq[0]:]
        giallo[r0:r1, rq[0]:] = False
    for ch, val in enumerate(fill):
        out[..., ch] = np.where(giallo, val, out[..., ch])
    a[200:, :] = out
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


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
        if re.search(r"lezione\s*$", txt, re.I):     # «Le parole della lezione» + «4C…» non diventi «lezione 4» (C1)
            txt = txt.rstrip() + "."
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
    c.setFont("Helvetica-Bold", 8)
    y = MARG + 2 * mm
    c.drawString(MARG, y, materia.upper())
    c.drawRightString(A4W - MARG, y, "Pagina %d" % n)


CAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "caratteri")


def _a_capo(draw, testo, font, larg):
    righe, r = [], ""
    for w in testo.split():
        prova = (r + " " + w).strip()
        if draw.textlength(prova, font=font) <= larg or not r:
            r = prova
        else:
            righe.append(r); r = w
    if r:
        righe.append(r)
    return righe


def copertina_disegnata(materia, titolo, size):
    """Copertina con la grafica delle slide: fondo bianco, logo, MATERIA in blu Telesio, titolo in blu notte
    (Bricolage Grotesque 800), trattino giallo. Niente immagini, niente docente, niente numero di lezione."""
    from PIL import ImageDraw, ImageFont
    W, H = size
    im = Image.new("RGB", (W, H), "white")
    dr = ImageDraw.Draw(im)
    try:
        logo = Image.open(os.path.join(CAR, "logo_telesio.png")).convert("RGBA")
        logo = logo.resize((150, round(150 * logo.height / logo.width)), Image.LANCZOS)
        im.paste(logo, (110, 70), logo)
    except Exception:
        pass
    fm = ImageFont.truetype(os.path.join(CAR, "Figtree-Bold.ttf"), 30)
    y = 300
    for r in _a_capo(dr, materia.upper(), fm, W - 260):
        dr.text((110, y), r, font=fm, fill=(0x20, 0x60, 0xAF)); y += 44
    y += 30
    for size_t in (120, 104, 90, 78):
        ft = ImageFont.truetype(os.path.join(CAR, "BricolageGrotesque-ExtraBold.ttf"), size_t)
        rt = _a_capo(dr, titolo, ft, W - 260)
        if len(rt) <= 3:
            break
    for r in rt:
        dr.text((106, y), r, font=ft, fill=(0x0B, 0x15, 0x30)); y += int(size_t * 1.12)
    dr.rectangle((110, y + 30, 260, y + 42), fill=(0xFF, 0xE6, 0x00))
    return im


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
    ap.add_argument("--copertina", help="immagine della copertina (Parte 2 e seguenti: la copertina della Parte 1)")
    ap.add_argument("--solo-mappe", action="store_true", help="scrive solo il PDF MAPPE (primo giro per Sara)")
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
    CROP_BASSO = 1080 - trova_crop(fs, ocr)
    SH = SW * (1080 - CROP_BASSO) / 1920
    print("taglio in basso:", CROP_BASSO, "px")
    # argomenti: titolo di ogni sezione T -> pagina
    pagine = []   # (img, righe_ocr, tipo, chiave)
    os.makedirs(a.lavoro + "/hi", exist_ok=True)
    from PIL import ImageDraw
    def da_scartare(testo):
        t = testo.replace("’", "'")
        return (("domande" in t and ("80%" in t or "80 %" in t)) or "verifica finale" in t
                or "tutti i contenuti riprodotti" in t or t.strip().startswith("grazie") or " grazie " in " " + t[:25] + " "
                or (t.strip().startswith("ora torniamo") and len(t.strip()) < 70)
                or re.search(r"quiz\W{0,5}domanda|domanda \d+ di \d+", t)
                or re.search(r"buonostudio|verificadisbarramento|finedellalezione|finedellaparte|allaprossima|pausadelvideo", t.replace(" ", ""))
                or re.search(r"^\W*(quiz|verifica)\b", t.strip())
                or ("videolezione" in t.replace(" ", "") and len(t) < 400))     # copertina del video: la copertina si disegna (C1)     # schede delle domande dei quiz (C1)     # scheda di passaggio quasi vuota (C1)
    def prepara(raw, ty, normalizza):
        im = raw.copy()
        if normalizza and ty not in ("C", "T", "M"):
            im = card_uguali(im)
        if ty not in ("C", "T", "M"):
            rq = a.togli_docente or riquadro_etichetta(im, ocr) or riquadro_docente(im)   # niente riquadro del docente né fascia col nome
            if rq:
                im = riempi_fondo(im, rq)
                im = togli_ombra_colonna(im, rq)
        im = im.crop((0, 0, im.width, round(im.height * (1080 - CROP_BASSO) / 1080)))
        if im.width > JPG_W:
            im = im.resize((JPG_W, round(JPG_W * im.height / im.width)), Image.LANCZOS)
        return im
    ancora = False
    for t, ty, k in sc:
        if ty == "TI":
            ancora = True; continue
        for dt in ((0, 1, 2, 3) if ty == "C" else (0, -1, -2)):
            tt = max(0.0, t + dt)
            raw = frame_alta(a.video, tt, "%s/hi/%07.2f.png" % (a.lavoro, tt))
            raw2 = frame_alta(a.video, tt + 0.4, "%s/hi/%07.2f_b.png" % (a.lavoro, tt))
            raw0 = frame_alta(a.video, max(0.0, tt - 0.4), "%s/hi/%07.2f_a.png" % (a.lavoro, tt))
            _g = lambda r: np.asarray(r.convert("L").resize((192, 108)), np.float32)[:, :140]
            mov = max(float(np.abs(_g(raw) - _g(raw2)).mean()), float(np.abs(_g(raw) - _g(raw0)).mean()))   # prima E dopo (C1)
            if mov > 4.0 and (dt != (-2 if ty != "C" else 3) or ty == "COMPITI"):    # dissolvenza in corso: provo un altro istante (C1)
                continue
            im = prepara(raw, ty, True)
            if not pagina_sbiadita(im):
                break
        else:
            print("   scartata (vuota/sbiadita):", k, t); continue
        righe = ocr_pagina(ocr, im)
        testo = " ".join(x[1] for x in righe).lower()
        if ty not in ("C", "T") and da_scartare(testo):
            print("   scartata (quiz/verifica/grazie):", k, t); continue
        if ty != "M" and not re.search(r"ripasso|che cosa abbiamo visto|quello che abbiamo visto|prima di ripartire|prima di continuare", testo) and ("concetto centrale" in testo.replace(" ", "").replace("concettocentrale", "concetto centrale") or "mappa del professore" in testo or "mappa della lezione" in testo or "legenda" in testo or ("dateesequenze" in testo.replace(" ", "") and "esempieopere" in testo.replace(" ", ""))):     # mappa riconosciuta dalla legenda
            ty = "M"
            im = prepara(raw, ty, False); righe = ocr_pagina(ocr, im)
        norm = re.sub(r"[^a-z0-9]", "", testo)
        if pagine and ty not in ("T", "C") and norm and difflib.SequenceMatcher(None, norm, pagine[-1][4]).ratio() >= 0.93:
            print("   doppione:", k, t); continue
        if ancora and ty not in ("T", "C"):
            ty_ancora, ancora = True, False
        else:
            ty_ancora = False
        pagine.append((im, righe, ty, k, norm, ty_ancora))
        print("  ", k, t, ty, len(righe), "righe", flush=True)

    # mappe costruite ramo per ramo: di una serie di fotogrammi consecutivi della stessa mappa tengo la più completa
    pulite = []
    for p_ in pagine:
        if pulite and p_[2] == "M" and pulite[-1][2] == "M" and p_[3] == pulite[-1][3]:
            if len(p_[1]) >= len(pulite[-1][1]):
                pulite[-1] = p_
            continue
        pulite.append(p_)
    pagine = pulite

    # card che compaiono una alla volta: una sola pagina per slide (C1, 31/12). Se tutto il testo di una
    # pagina è già nella pagina successiva (stessa slide con una card in più), la pagina prima si toglie.
    def _righe_norm(r):
        def _c(x):
            try:
                return float(x[2]) >= 0.5
            except Exception:
                return True
        return [re.sub(r"[^a-z0-9]", "", x[1].lower()) for x in r if _c(x) and len(re.sub(r"[^a-z0-9]", "", x[1].lower())) >= 4]
    def contenuta(ra, rb, soglia=0.9, ia=None, ib=None):
        A, Bn = _righe_norm(ra), _righe_norm(rb)
        if not A or not Bn:
            return False
        dentro = sum(1 for x in A if any(x == y or difflib.SequenceMatcher(None, x, y).ratio() >= 0.88 for y in Bn))
        if dentro < soglia * len(A) and ia is not None and ib is not None:
            # l'OCR a volte perde una riga: se nel fotogramma dopo, nello stesso posto, c'è la stessa scritta, conta (C1)
            ga = np.asarray(ia.convert("L"), np.float32); gb = np.asarray(ib.convert("L"), np.float32)
            for x in ra:
                nx = re.sub(r"[^a-z0-9]", "", x[1].lower())
                if len(nx) < 4 or any(nx == y or difflib.SequenceMatcher(None, nx, y).ratio() >= 0.88 for y in Bn):
                    continue
                xs = [int(p[0]) for p in x[0]]; ys = [int(p[1]) for p in x[0]]
                if ga.shape == gb.shape and max(ys) > min(ys) and max(xs) > min(xs):
                    za = ga[min(ys):max(ys), min(xs):max(xs)]; zb = gb[min(ys):max(ys), min(xs):max(xs)]
                    ma = za > (np.median(za) + 60) if np.median(za) < 128 else za < (np.median(za) - 60)
                    mb = zb > (np.median(zb) + 60) if np.median(zb) < 128 else zb < (np.median(zb) - 60)
                    if ma.sum() > 20 and (ma ^ mb).sum() < 0.35 * max(ma.sum(), 1):     # stesse lettere nello stesso posto
                        dentro += 1
        return dentro >= soglia * len(A) and len(Bn) >= len(A)
    def unisci(pagine):
        unite = []
        for p_ in pagine:
            j = len(unite) - 1
            while j >= 0 and unite[j][2] == "M":      # le mappe vanno nell'altro PDF: si guarda la pagina prima (C1)
                j -= 1
            if j >= 0 and p_[2] not in ("T", "C", "M") and unite[j][2] not in ("T", "C", "M") and contenuta(unite[j][1], p_[1], 0.75 if p_[2] in ("R", "GLOSS", "RIPFIN") else 0.8, unite[j][0], p_[0]):
                anc = unite[j][5] or p_[5]
                del unite[j]
                unite.append(p_[:5] + (anc,))
                print("   unita alla successiva (card in più):", p_[3], flush=True)
                continue
            unite.append(p_)
        return unite

    pagine = unisci(pagine)

    # C1 (01/01): ogni schermata una volta sola. Si confronta con TUTTE le pagine già tenute (testo e pixel).
    tenute, impronte = [], []
    for p_ in pagine:
        imp = np.asarray(p_[0].convert("L").crop((0, 0, COL_X, p_[0].height)).resize((96, 54)), np.float32)
        doppia = False
        for q_, iq in zip(tenute, impronte):
            px = float(np.abs(imp - iq).mean())
            tr = difflib.SequenceMatcher(None, p_[4], q_[4]).ratio() if (p_[4] and q_[4]) else (1.0 if not p_[4] and not q_[4] else 0.0)
            if (px < 1.0 and tr >= 0.8) or (px < 2.5 and tr >= 0.9) or (len(p_[4]) > 40 and q_[2] == p_[2] and tr >= 0.95):
                doppia = True; break
        if doppia:
            print("   già vista, tolta:", p_[3], flush=True); continue
        tenute.append(p_); impronte.append(imp)
    # C1: compiti (anche quelli che scorrono): si tiene una pagina solo se porta righe nuove; poi si tolgono
    # quelle le cui righe nuove sono tutte in pagine tenute dopo.
    def _rn(r):
        return [re.sub(r"[^a-z0-9]", "", x[1].lower()) for x in r if len(re.sub(r"[^a-z0-9]", "", x[1].lower())) >= 6]
    def _e_compiti(p_):
        testa = " ".join(x[1] for x in sorted(p_[1], key=lambda x: min(q[1] for q in x[0]))[:3]).lower()
        return p_[3] == "COMPITI" or (p_[2] not in ("T", "C", "M") and re.search(r"\bcompit[io]\b", testa) is not None)
    comp = [i for i, p_ in enumerate(tenute) if _e_compiti(p_)]
    if comp:
        def _cop(x, S):
            return any(x == y or x in y or y in x or difflib.SequenceMatcher(None, x, y).ratio() >= 0.85 for y in S)
        viste, tieni = [], []
        for i in comp:
            nuove = [x for x in _rn(tenute[i][1]) if not _cop(x, viste)]
            if nuove:
                tieni.append(i); viste += nuove
        finale = []
        for q, i in enumerate(tieni):
            altre = [x for j in tieni[q + 1:] + finale for x in _rn(tenute[j][1])]
            if [x for x in _rn(tenute[i][1]) if not _cop(x, altre)]:
                finale.append(i)
        via = set(comp) - set(finale)
        for i in via:
            print("   compiti già in altra pagina, tolta:", tenute[i][3], flush=True)
        tenute = [p_ for i, p_ in enumerate(tenute) if i not in via]
    pagine = unisci(tenute)      # seconda passata: dopo aver tolto i doppioni le pagine vicine sono cambiate (C1)

    # C1 (01/01): la copertina si DISEGNA sempre (grafica delle copertine: solo materia esatta e titolo, niente
    # immagini); i fotogrammi di copertina del video non entrano nella dispensa.
    ref = pagine[0][0]
    pagine = [p_ for p_ in pagine if p_[2] != "C"]
    cv = copertina_disegnata(a.materia, a.titolo, ref.size)
    pagine.insert(0, (cv, ocr_pagina(ocr, cv), "C", "COPERTINA", "", False))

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
        if ty == "M" or k == "MAPFIN":
            if any(p[4] and difflib.SequenceMatcher(None, p[4], q[4]).ratio() >= 0.9 for q in mappe):
                print("   mappa doppia (già nel PDF MAPPE):", k, flush=True); continue
            mappe.append(p)
            voci_mappe.append(("Mappa della lezione" if k == "MAPFIN" else (corrente or "Mappa %d" % len(mappe)), len(mappe) - 1))
        else:
            dispensa.append(p)
    pos_disp = {id(p): max(n - 1, 0) for n, p in enumerate(dispensa)}   # posizione nel corpo (la copertina è la 0)
    voci_disp = [(titolo_di[i], pos_disp[id(pagine[i])]) for i, _ in arg if id(pagine[i]) in pos_disp]

    if len(mappe) == 1:
        voci_mappe = [("Mappa della lezione", 0)]
    cop = pagine[0]
    if not a.solo_mappe:
        scrivi(a.out, a, cop, dispensa[1:], "Argomenti", voci_disp, None)
    if a.mappe_out:
        scrivi(a.mappe_out, a, cop, mappe, "Mappe", [(t, n) for t, n in voci_mappe], "MAPPE")


def scrivi(out, a, cop, corpo, nome_indice, voci, etichetta):
    voci = [v for v in voci if 0 <= v[1] < len(corpo)]    # voci senza pagina non si possono collegare
    c = canvas.Canvas(out, pagesize=(A4W, A4H))
    c.setTitle("%s · %s%s" % (a.materia, a.titolo, " · MAPPE" if etichetta else ""))
    c.setAuthor("Centro Studi Telesio"); c.setSubject(a.materia)

    def schermata(p, num):
        im, righe = p[0], p[1]
        x0, y0 = MARG, (A4H - SH) / 2 + 4 * mm
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=95, optimize=True, subsampling=0); buf.seek(0)
        c.drawImage(ImageReader(buf), x0, y0, SW, SH)
        c.saveState()
        testo_invisibile(c, righe, x0, y0, SW, SH, im.width, im.height)
        c.restoreState()
        piede(c, a.materia, num)
        return x0, y0

    x0, y0 = schermata(cop, 1)
    if etichetta:   # scritta «MAPPE» in basso a sinistra sulla copertina (giallo su fondo scuro, blu su chiaro)
        scuro = float(np.asarray(cop[0].convert("L").resize((32, 18))).mean()) < 120
        c.setFillColorRGB(*((1, 0.9, 0) if scuro else BLU)); c.setFont("Helvetica-Bold", 36)
        c.drawString(x0 + 12 * mm, y0 + 12 * mm, etichetta)
    c.bookmarkPage("p1"); c.addOutlineEntry("Copertina", "p1", 0)
    c.showPage()
    c.setFillColorRGB(*BLU); c.setFont("Helvetica-Bold", 30)
    c.drawString(MARG, A4H - MARG - 12 * mm, nome_indice)
    c.setStrokeColorRGB(1, 0.9, 0); c.setLineWidth(2.5)
    c.line(MARG, A4H - MARG - 17 * mm, MARG + 40 * mm, A4H - MARG - 17 * mm)
    y = A4H - MARG - 36 * mm
    for j, (txt, pos) in enumerate(voci):
        num = pos + 3      # copertina = 1, indice = 2, poi le pagine del corpo (C1: era +2, sfalsato di uno)
        c.setFillColorRGB(*BLU); c.setFont("Helvetica-Bold", 16)
        c.drawString(MARG, y, "%d" % (j + 1))
        c.setFillColorRGB(*BLU_NOTTE); c.setFont("Helvetica", 16)
        c.drawString(MARG + 10 * mm, y, txt)
        c.setFont("Helvetica-Bold", 16)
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
