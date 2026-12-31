#!/usr/bin/env python3
"""Timeline di una Parte di videolezione ricavata dal video finale (per dispensa.py).

Uso:
  python3 timeline_da_video.py --frames DIR_1FPS --pagina videolezioni/<tag>/index.html --out timeline.json
          [--scheda-out scheda.json]
  (oppure --video V.mp4: estrae da sola i fotogrammi a 1 fps in --lavoro/f1)

Scrive [[chiave, inizio_s, etichetta], ...] nel formato che `normalizza_timeline` di dispensa.py accetta
(la durata di un pezzo va fino all'inizio del pezzo dopo). Tipi di chiave:
  SIGLA, COPERTINA, D0 (docente sulla copertina: salta), D00 (introduzione con altre schermate),
  SP (spiegone a inizio Parte), Tn titolo argomento, Dn lezione/docente, An approfondimento,
  Mn mappa, Rn ripasso, Qn quiz, GL glossario, RF ripasso finale, MAPFIN mappa finale,
  VE verifica finale, SIGLAFIN, CI intro compiti, COMP compiti.
Il numero dopo la lettera è  argomento*100 + progressivo (D101, A102, ...): dispensa.py guarda solo la lettera.

Come funziona: `var CFG` della pagina dà `tappe` (inizio di ogni argomento), `stops` (quiz) e `dur`.
Dentro ogni argomento i fotogrammi (1 fps, ridotti) si classificano: nero (sigla), scheda blu a tutto schermo,
schermata bianca con il riquadro del docente (fascia gialla nella colonna destra), bianca senza docente
(approfondimento), mappa (fondo bianco con riquadri pastello). Le schede blu si riconoscono con l'OCR
(rapidocr) solo sull'intestazione: «Ripasso», «Quiz», «Glossario», «… argomento», «Verifica finale», «Compiti».
"""
import argparse, glob, html, itertools, json, os, re, subprocess
import numpy as np
from PIL import Image

_OCR = None



from functools import lru_cache


@lru_cache(maxsize=24)
def apri(path):
    """Fotogramma di analisi (1 fps). Può essere estratto ridotto (960x540, più veloce): si riporta a 1920x1080
    perché tutte le misure sono in pixel a 1920. Le pagine della dispensa NON usano questi fotogrammi
    (si estraggono a piena risoluzione dal video, solo quelli scelti)."""
    im = Image.open(path)
    im.load()
    return im if im.width == 1920 else im.convert("RGB").resize((1920, 1080), Image.BILINEAR)

@lru_cache(maxsize=4096)
def ocr_testa(path, box=(0, 0, 1500, 420)):
    """OCR dell'intestazione (in alto a sinistra), in minuscolo."""
    global _OCR
    if _OCR is None:
        from rapidocr_onnxruntime import RapidOCR
        _OCR = RapidOCR()
    im = apri(path).convert("RGB").crop(box)
    im = im.resize((im.width // 2, im.height // 2))
    res, _ = _OCR(np.asarray(im))
    return " ".join(x[1] for x in (res or [])).lower().replace("’", "'")


def feat(p):
    im = Image.open(p); im.draft("RGB", (240, 135))
    a = np.asarray(im.convert("RGB").resize((240, 135)), dtype=np.int16)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mx, mn = a.max(2), a.min(2)
    navy = ((b - r > 12) & (mx < 90)).mean()
    black = (mx < 28).mean()
    white = (mn > 235).mean()
    gialli = (r > 200) & (g > 180) & (b < 120)
    pastel = ((mx - mn > 18) & (mn > 150) & ~gialli).mean()
    band = a[57:76, 178:232]          # fascia gialla del nome sotto il riquadro del docente (x≈1428-1848, y≈460-600)
    yb = ((band[..., 0] > 200) & (band[..., 1] > 180) & (band[..., 2] < 110)).mean()
    return dict(lum=float(a.mean()), navy=float(navy), black=float(black), white=float(white),
                pastel=float(pastel), yband=float(yb))


def classe(f):
    if f["black"] > 0.80:
        return "K"
    if f["navy"] > 0.50:
        return "N"
    if f["white"] > 0.30 and f["pastel"] > 0.05 and f["yband"] < 0.3:
        return "P"
    if f["white"] > 0.45:
        return "D" if f["yband"] > 0.3 else "W"
    return "X"


def spezza_mappe(F, s, e):
    """Due mappe di seguito (con una dissolvenza in mezzo) danno una sola corsa «mappa»: si separano dove i
    riquadri pastello calano di colpo (la mappa nuova ricomincia a costruirsi)."""
    out, ini, mx = [], s, 0.0
    for i in range(s + 1, e):
        mx = max(mx, F[i - 1]["pastel"])
        if F[i]["pastel"] < mx * 0.6 and F[i]["pastel"] < F[i - 1]["pastel"] - 0.04 and i - ini >= 5:
            out.append((ini, i)); ini, mx = i, 0.0
    out.append((ini, e))
    return out


def corse(cl):
    out, t = [], 0
    for k, g in itertools.groupby(cl):
        n = len(list(g)); out.append([k, t, t + n]); t += n
    return out


def liscia(cl):
    """I fotogrammi incerti (dissolvenze) prendono la classe del vicino; le corse di 1 s si fondono."""
    cl = list(cl)
    n = len(cl)
    for i in range(n):
        if cl[i] == "X":
            j = i
            while j < n and cl[j] == "X":
                j += 1
            cl[i] = cl[j] if j < n else (cl[i - 1] if i else "W")
    for _ in range(2):
        cs = corse(cl)
        for q, (k, a, z) in enumerate(cs):
            if z - a == 1 and 0 < q < len(cs) - 1 and k != "K":
                cl[a] = cs[q + 1][0] if cs[q + 1][0] == cs[q - 1][0] else cs[q + 1][0]
    return cl


def leggi_cfg(pagina):
    s = open(pagina, encoding="utf-8").read()
    cfg = json.loads(re.search(r"var CFG=(\{.*?\});\s*\n", s).group(1))
    tit = html.unescape(re.findall(r"<title>([^<]*)", s)[-1])
    return cfg, tit


def pulisci_argomento(n):
    return re.sub(r"^\s*\d+\s*[.)]\s*", "", n).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames"); ap.add_argument("--video"); ap.add_argument("--lavoro", default="lavoro_tl")
    ap.add_argument("--pagina", required=True, help="index.html della Parte (gh-pages)")
    ap.add_argument("--out", required=True); ap.add_argument("--scheda-out")
    ap.add_argument("--debug", action="store_true")
    ap.add_argument("--titolo", help="titolo della lezione: serve a riconoscere una copertina scura")
    a = ap.parse_args()
    if not a.frames:
        a.frames = os.path.join(a.lavoro, "f1"); os.makedirs(a.frames, exist_ok=True)
        if not glob.glob(a.frames + "/*.jpg"):
            subprocess.run(["ffmpeg", "-v", "error", "-i", a.video, "-vf", "fps=1", "-q:v", "3",
                            a.frames + "/%05d.jpg"], check=True)
    fs = sorted(glob.glob(a.frames + "/*.jpg"))
    n = len(fs)
    cfg, _ = leggi_cfg(a.pagina)
    F = [feat(f) for f in fs]
    cl = liscia([classe(f) for f in F])
    if a.debug:
        print(" ".join("%d%s%d" % (s, k, z - s) for k, s, z in corse(cl)))

    tappe = [t for t in cfg["tappe"] if t.get("t") is not None]
    stops = {s["q"]: s["t"] for s in cfg.get("stops", [])}
    tl = []

    def add(k, s, lab):
        tl.append([k, round(float(s), 2), lab])

    def inizio_quiz(t_stop, lim0):
        """La scheda «Quiz» comincia qualche secondo prima dello stop: la cerco con l'OCR all'indietro."""
        if t_stop is None:
            return None
        i = min(int(t_stop), n - 1)
        if cl[i] != "N":
            return float(t_stop)
        if "quiz" not in ocr_testa(fs[i]) and "domand" not in ocr_testa(fs[i], (0, 0, 1500, 800)):
            return float(t_stop)
        j = i
        while j - 1 > lim0 and cl[j - 1] == "N" and ("quiz" in ocr_testa(fs[j - 1]) or "domand" in ocr_testa(fs[j - 1], (0, 0, 1500, 800))):
            j -= 1
        return float(j)

    # --- prima del primo argomento: sigla, (spiegone), copertina, introduzione del docente
    t1 = int(tappe[0]["t"]) if tappe else n
    cs = [c for c in corse(cl[:t1])]
    cop = None
    for k, s, z in cs:
        if k in ("W", "D") and z - s >= 2:
            for t in range(s, min(z, s + 30), 2):
                tx = ocr_testa(fs[min(t + 1, z - 1)])
                if "videolezione" in tx.replace(" ", "") or "introduzione" in tx.replace(" ", ""):
                    # la copertina completa: il fotogramma con più scritte (l'elenco degli argomenti può comparire
                    # dopo) e senza evidenziatore giallo, prima che arrivi il docente
                    best, bk = min(t + 1, z - 1), None
                    us = list(range(t, min(t1 - 2, t + 120)))     # anche col docente: nella dispensa viene tolto
                    INK, GI = {}, {}
                    for u in us:
                        x = np.asarray(apri(fs[u]).convert("RGB").crop((0, 0, 1380, 980)).resize((276, 196)), np.int16)
                        giallo = (x[..., 0] > 200) & (x[..., 1] > 170) & (x[..., 2] < 140)
                        INK[u] = ((x.min(2) < 200) & ~giallo).mean(); GI[u] = giallo.mean()
                    for u in us:
                        vicini = [GI.get(v, 1) for v in range(u - 2, u + 3)]
                        fermo = all(abs(INK.get(v, 0) - INK[u]) < 0.002 for v in range(u - 2, u + 3))
                        key = (max(vicini) < 0.002 and fermo, round(INK[u], 3))
                        if bk is None or key[0] > bk[0] or (key[0] == bk[0] and key[1] > bk[1] + 0.002):
                            best, bk = u, key
                    cop = (best, t, z); break
            if cop:
                break
    if cop is None and a.titolo:
        # copertina scura (vecchia grafica): una scheda blu prima del primo argomento col titolo della lezione
        tn = re.sub(r"[^a-z0-9]", "", a.titolo.lower())
        for k, s, z in cs:
            if k == "N" and z - s >= 2 and s > 2:
                u = (s + z) // 2
                tx = re.sub(r"[^a-z0-9]", "", ocr_testa(fs[u], (0, 0, 1500, 800)))
                if tn and tn in tx:
                    cop = (min(z - 1, s + 2), s, z); break
    if cop is None:
        for k, s, z in cs:
            add("SIGLA" if (k == "K" and s < 3) else "D00", s, "Introduzione")
    else:
        tc, t0 = cop[0], cop[1]
        ref = np.asarray(apri(fs[tc]).convert("L").crop((0, 0, 1380, 960)).resize((138, 96)), np.float32)
        for k, s, z in cs:
            if k == "K":
                add("SIGLA", s, "Sigla")        # la sigla (fondo nero) può venire anche dopo la copertina
            elif s < t0:
                add("SP", s, "Spiegone")
        add("COPERTINA", tc - 1.5, "Copertina")
        # da quando compare la copertina al primo argomento: uguale alla copertina (anche col docente o con
        # un argomento evidenziato) -> D0 (salta); schermate diverse -> D00
        ultimo = None
        for t in range(t0, t1):
            if tc - 2 <= t <= tc + 2:
                continue
            im = np.asarray(apri(fs[t]).convert("L").crop((0, 0, 1380, 960)).resize((138, 96)), np.float32)
            lab = "D00" if float(np.abs(im - ref).mean()) > 6 else "D0"
            if cl[t] == "K":
                lab = "SIGLA"
            if lab != ultimo:
                add(lab, t if t > tc else t, "Introduzione"); ultimo = lab

    tl.sort(key=lambda e: e[1])      # sigla, spiegone, copertina, introduzione in ordine di tempo
    # --- argomenti
    scheda = []
    for i, tp in enumerate(tappe, 1):
        s0 = int(round(tp["t"]))
        fine_arg = int(tappe[i]["t"]) if i < len(tappe) else n
        qs = inizio_quiz(stops.get(tp.get("q")), s0)
        lim = int(qs) if qs is not None and s0 < qs <= fine_arg else fine_arg
        scheda.append({"titolo": pulisci_argomento(tp["n"])})
        # titolo: la scheda blu all'inizio
        z = s0
        while z < lim and cl[z] == "N":
            z += 1
        if z == s0:
            while z < min(lim, s0 + 4) and cl[z] == "X":
                z += 1
        add("T%d" % i, tp["t"], scheda[-1]["titolo"])
        prog = 0
        pezzi = []
        for k, s, e in corse(cl[z:lim]):
            s, e = s + z, e + z
            pezzi += [(k, s1, e1) for s1, e1 in spezza_mappe(F, s, e)] if k == "P" else [(k, s, e)]
        for k, s, e in pezzi:
            prog += 1
            if k == "D":
                key = "D"
            elif k == "P":
                # mappa solo se lo dice la scheda (legenda, «mappa»): le slide con dipinti hanno anche colori pastello
                tx = ocr_testa(fs[max(s, e - 3)], (0, 0, 1920, 200))
                key = "M" if ("mappa" in tx or "concetto" in tx or "legenda" in tx or "conseguenze" in tx) else "A"
            elif k == "N":
                tx = ocr_testa(fs[(s + e) // 2])
                key = "R" if "ripasso" in tx or "ricordare" in tx else ("Q" if "quiz" in tx else "A")
            else:
                key = "A"
            if tl and tl[-1][0][0] == key and tl[-1][0][:1] != "T" and key != "M":
                continue       # stessa natura del pezzo prima: continua
            add("%s%d%02d" % (key, i, prog), s, {"D": "Lezione", "A": "Approfondimento", "M": "Mappa",
                                                 "R": "Ripasso", "Q": "Quiz"}[key])
        if lim < fine_arg:
            add("Q%d" % i, lim, "Quiz")
            if i == len(tappe):
                # dopo l'ultimo quiz: fine della lezione
                coda(fs, cl, tl, lim, n, add, stops, F)
    if a.scheda_out:
        json.dump({"argomenti": scheda}, open(a.scheda_out, "w"), ensure_ascii=False, indent=1)
    json.dump(tl, open(a.out, "w"), ensure_ascii=False, indent=0)
    print("timeline:", len(tl), "pezzi ->", a.out)
    if a.debug:
        for e in tl:
            print("  ", e)


LEGENDA = ("concetto centrale", "concettocentrale", "date e sequenze", "dateesequenze", "esempi e opere", "esempieopere")


def coda(fs, cl, tl, lim, n, add, stops, F=None):
    """Dopo l'ultimo quiz: glossario, ripasso finale, mappa finale, verifica, sigla finale, compiti.
    Ogni corsa si etichetta con l'OCR dell'intestazione, ogni 2 s (le schede cambiano dentro la stessa corsa blu)."""
    def etichetta(t, k):
        if k == "K":
            return "SIGLAFIN"
        tx = ocr_testa(fs[t], (0, 0, 1920, 800))
        if k in ("W", "P", "D") and (any(x in tx for x in LEGENDA) or "mappa" in tx):
            return "MAPFIN"
        if "tutti i contenuti" in tx or "diritti" in tx:
            return "SIGLAFIN"
        if "grazie per l'attenzione" in tx.replace("’", "'") and k != "N":
            return "SIGLAFIN"
        if "verifica finale" in tx or "domande su tutta" in tx:
            return "VE"
        if "compiti" in tx:
            return "COMP"
        if "glossario" in tx or "parole chiave" in tx:
            return "GL"
        if k == "P":
            return "MAPFIN"
        if "quiz" in tx:
            return "Q"
        return "RF"
    # la scheda del quiz: salto finché resta «quiz»
    t = lim
    while t < n and cl[t] == "N" and "quiz" in ocr_testa(fs[t]):
        t += 1
    ultimo = None
    prec = None      # (fotogramma ridotto, etichetta): se la schermata non è cambiata non si rifà l'OCR
    for k, s, e in corse(cl[t:]):
        s, e = s + t, e + t
        for u in range(s, e, 2):
            im = np.asarray(Image.open(fs[u]).convert("L").resize((160, 90)), np.float32)
            if prec is not None and prec[2] == k and float(np.abs(im - prec[0]).mean()) < 4:
                lab = prec[1]
            else:
                lab = etichetta(u, k)
            prec = (im, lab, k)
            if lab == "Q":
                lab = "VE"
            if lab != ultimo:
                if lab == "COMP" and ultimo != "CI":
                    # prima la scheda di apertura dei compiti (pochi secondi), poi i compiti veri
                    add("CI", u, "Compiti")
                    ultimo = "CI"
                    # se i compiti durano poco è solo l'apertura
                    if e - u <= 6:
                        break
                    add("COMP", min(u + 4, e - 1), "Compiti"); ultimo = "COMP"; continue
                add(lab, u, {"SIGLAFIN": "Sigla finale", "VE": "Verifica finale", "GL": "Glossario",
                             "MAPFIN": "Mappa della lezione", "RF": "Ripasso finale", "QX": "Quiz",
                             "COMP": "Compiti"}.get(lab, lab))
                ultimo = lab
    # due o più mappe di seguito: una chiave per mappa (MAPFIN, MAPFIN2, ...)
    if F is not None:
        q = 0
        while q < len(tl):
            if tl[q][0] == "MAPFIN":
                s0 = int(tl[q][1]); e0 = int(tl[q + 1][1]) if q + 1 < len(tl) else n
                pezzi = spezza_mappe(F, s0, e0)
                for j, (a1, _) in enumerate(pezzi[1:], 2):
                    tl.insert(q + j - 1, ["MAPFIN%d" % j, float(a1), "Mappa della lezione"])
                q += len(pezzi)
            else:
                q += 1


if __name__ == "__main__":
    main()
