#!/usr/bin/env python3
"""Dispensa A4 + PDF MAPPE di UNA Parte, dal video su Vimeo (prof. Mazzotti; vale per ogni materia col
riquadro 4:3 e la fascia gialla).

Uso:
  python3 fai_parte.py <tag> --pagine DIR_GH/videolezioni --dest DIR_RAMO --lavoro DIR \
      [--materia "Letteratura italiana V"] [--titolo "..."] [--token /root/vimeo_privato/token.txt]

Passi: legge `var CFG` (vimeo, dur, tappe, stops) e il titolo da <pagine>/<tag>/index.html, scarica la
rendition 1080p da Vimeo (token letto da file, mai stampato), controlla la durata (dur ±2 s), estrae i
fotogrammi a 1 fps, fa la timeline (timeline_da_video.py), impagina (dispensa_mazzotti.py), lancia il
controllo duro (controllo_dispensa.py) su dispensa e MAPPE e cancella video e fotogrammi.
Scrive i PDF in <dest>/dispense/<Materia>/lezNN_ParteN_<titolo>_dispensa(.pdf|_MAPPE.pdf),
i fogli di miniature in <lavoro>/fogli/ e stampa una riga ESITO <tag> OK|PROBLEMA <motivo>.
"""
import argparse, html, json, os, re, shutil, subprocess, sys, urllib.request

QUI = os.path.dirname(os.path.abspath(__file__))
MATERIE = {"letteratura-V": "Letteratura italiana V", "storia-arte-V": "Storia dell'arte V",
           "psicologia-I-II": "Psicologia", "storia-V": "Storia V", "storia-III": "Storia III",
           "scienze-umane-III-V": "Scienze umane"}
NOMI_MATERIA = {"letteratura v", "letteratura italiana (v)", "letteratura italiana v", "psicologia",
                "storia dell'arte v", "storia v", "storia iii", "scienze umane", "storia dell'arte"}


def titolo_da_pagina(t, materia):
    parti = [p.strip() for p in t.replace("’", "'").split("·")]
    out = []
    for p in parti:
        if not p or re.match(r"^(Lezione|Parte)\s*\d+$", p, re.I) or p.lower() in NOMI_MATERIA \
                or p.lower() == materia.lower().replace("’", "'"):
            continue
        out.append(p)
    # torna al testo originale (apostrofi tipografici compresi)
    orig = [p.strip() for p in t.split("·")]
    for p in orig:
        if out and p.replace("’", "'") == out[0]:
            return p
    return out[0] if out else ""


def pulisci(s):
    return re.sub(r"[^\w\-]+", "_", s, flags=re.U).strip("_")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tag"); ap.add_argument("--pagine", required=True); ap.add_argument("--dest", required=True)
    ap.add_argument("--lavoro", required=True); ap.add_argument("--materia"); ap.add_argument("--titolo")
    ap.add_argument("--token", default="/root/vimeo_privato/token.txt"); ap.add_argument("--tieni", action="store_true")
    ap.add_argument("--video", help="video già scaricato (es. dalla Parte prima, in parallelo): viene spostato")
    ap.add_argument("--solo-mappe", help="fa solo il PDF MAPPE e lo scrive in questo file (copia di prova)")
    ap.add_argument("--solo-scarica", help="scarica soltanto il video in questo file e termina (per scaricare in anticipo)")
    a = ap.parse_args()
    m = re.match(r"(.+)-lez(\d+)-p(\d+)$", a.tag)
    base, lez, parte = m.group(1), int(m.group(2)), int(m.group(3))
    materia = a.materia or MATERIE[base]
    pag = os.path.join(a.pagine, a.tag, "index.html")
    s = open(pag, encoding="utf-8").read()
    cfg = json.loads(re.search(r"var CFG=(\{.*?\});\s*\n", s).group(1))
    titolo = a.titolo or titolo_da_pagina(html.unescape(re.findall(r"<title>([^<]*)", s)[-1]), materia)
    w = os.path.join(a.lavoro, a.tag); os.makedirs(w, exist_ok=True)
    vid = os.path.join(w, "v.mp4")

    def esito(ok, motivo=""):
        print("ESITO", a.tag, "OK" if ok else "PROBLEMA", motivo, flush=True)
        if not a.tieni:
            shutil.rmtree(w, ignore_errors=True)
        sys.exit(0 if ok else 1)

    import time
    T = {"inizio": time.time()}
    def tempo(nome):
        T[nome] = time.time()
    if a.solo_scarica:
        vid = a.solo_scarica
    # 1. video
    if a.video and os.path.exists(a.video) and not a.solo_scarica:
        shutil.move(a.video, vid)
        tok = None
    else:
        tok = open(a.token).read().strip()
    if tok is None:
        pass
    else:
     tok_ok = True
     req = urllib.request.Request("https://api.vimeo.com/videos/%s?fields=download" % cfg["vimeo"],
                                  headers={"Authorization": "bearer " + tok})
     try:
         d = json.load(urllib.request.urlopen(req, timeout=60))
     except Exception as e:
         esito(False, "Vimeo non risponde (%s)" % type(e).__name__)
     link = [x for x in d.get("download", []) if x.get("rendition") == "1080p"]
     if not link:
         esito(False, "su Vimeo manca la versione 1080p")
     for prova in range(5):      # la connessione a volte si interrompe: si riprende da dove era arrivata
         if subprocess.run(["curl", "-sS", "-L", "--retry", "3", "--retry-all-errors", "-C", "-", "-o", vid,
                            link[0]["link"]]).returncode == 0:
             break
     else:
         esito(False, "download non riuscito")
    if a.solo_scarica:
        sys.exit(0)
    tempo("download")
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", vid],
                               capture_output=True, text=True).stdout.strip() or 0)
    if abs(dur - float(cfg["dur"])) > 2:
        esito(False, "durata del video %.1f s diversa da dur %.1f s" % (dur, cfg["dur"]))
    # 2. fotogrammi, timeline
    os.makedirs(w + "/L/f1", exist_ok=True)
    # fotogrammi di analisi: 1 fps, ridotti a 960x540, decodifica veloce (le pagine si estraggono poi a piena qualità)
    subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-skip_loop_filter", "all", "-flags2", "fast", "-skip_frame", "noref", "-i", vid,
                    "-vf", "fps=1,scale=960:540", "-q:v", "4", w + "/L/f1/%05d.jpg"], check=True)
    tempo("fotogrammi")
    if a.solo_mappe:
        tp = [t for t in cfg.get("tappe", []) if t.get("t") is not None]
        json.dump({"argomenti": [{"titolo": re.sub(r"^\s*\d+\s*[.)]\s*", "", t["n"]).strip()} for t in tp]},
                  open(w + "/scheda.json", "w"), ensure_ascii=False)
        outm = a.solo_mappe
        if os.path.exists(outm):
            os.remove(outm)
        r = subprocess.run([sys.executable, os.path.join(QUI, "dispensa_mazzotti.py"), "--video", vid, "--timeline", "-",
                            "--scheda", w + "/scheda.json", "--materia", materia, "--titolo", titolo, "--out", "-",
                            "--mappe-out", outm, "--lavoro", w + "/L", "--solo-mappe"], capture_output=True, text=True)
        open(os.path.join(a.lavoro, a.tag + "_log.txt"), "w").write(r.stdout + r.stderr)
        if r.returncode:
            esito(False, "mappe: " + (r.stderr.strip().split("\n") or [""])[-1][:150])
        if not os.path.exists(outm):
            esito(True, "NESSUNA_MAPPA")
        r = subprocess.run([sys.executable, os.path.join(QUI, "controllo_dispensa.py"), outm, "--foglio",
                            os.path.join(a.lavoro, "fogli"), "--json", os.path.join(a.lavoro, a.tag + "_controllo.json")],
                           capture_output=True, text=True)
        print("  ", r.stdout.strip())
        fg = os.path.join(a.lavoro, "fogli", os.path.basename(outm).replace(".pdf", "_foglio.jpg"))
        if os.path.exists(fg):
            shutil.copy(fg, os.path.join(a.lavoro, "fogli", a.tag + "_MAPPE_foglio.jpg"))
        if r.returncode:
            esito(False, "controllo duro MAPPE: " + r.stdout.strip()[:150])
        esito(True, "MAPPE %s p." % subprocess.run(["pdfinfo", outm], capture_output=True, text=True).stdout.split("Pages:")[1].split()[0])
    r = subprocess.run([sys.executable, os.path.join(QUI, "timeline_da_video.py"), "--frames", w + "/L/f1", "--pagina", pag,
                        "--out", w + "/timeline.json", "--scheda-out", w + "/scheda.json", "--titolo", titolo], capture_output=True, text=True)
    open(w + "/log_timeline.txt", "w").write(r.stdout + r.stderr)
    tempo("timeline")
    if r.returncode:
        esito(False, "timeline: " + (r.stderr.strip().split("\n") or [""])[-1][:150])
    # 3. impaginazione
    cart = os.path.join(a.dest, "dispense", materia); os.makedirs(cart, exist_ok=True)
    nome = "lez%02d_Parte%d_%s" % (lez, parte, pulisci(titolo))
    out, outm = os.path.join(cart, nome + "_dispensa.pdf"), os.path.join(cart, nome + "_dispensa_MAPPE.pdf")
    for f in (out, outm):
        if os.path.exists(f):
            os.remove(f)
    r = subprocess.run([sys.executable, os.path.join(QUI, "dispensa_mazzotti.py"), "--video", vid, "--timeline", w + "/timeline.json",
                        "--scheda", w + "/scheda.json", "--materia", materia, "--titolo", titolo, "--out", out,
                        "--mappe-out", outm, "--lavoro", w + "/L"], capture_output=True, text=True)
    open(os.path.join(a.lavoro, a.tag + "_log.txt"), "w").write(r.stdout + r.stderr)
    if r.returncode or not os.path.exists(out):
        esito(False, "impaginazione: " + (r.stderr.strip().split("\n") or [""])[-1][:150])
    tempo("pdf")
    # 4. controllo duro
    pdfs = [out] + ([outm] if os.path.exists(outm) else [])
    r = subprocess.run([sys.executable, os.path.join(QUI, "controllo_dispensa.py")] + pdfs +
                       ["--foglio", os.path.join(a.lavoro, "fogli"), "--json", os.path.join(a.lavoro, a.tag + "_controllo.json")],
                       capture_output=True, text=True)
    tempo("controllo")
    k_ = list(T)
    print("   TEMPI " + " ".join("%s %ds" % (k_[q], T[k_[q]] - T[k_[q - 1]]) for q in range(1, len(k_))) +
          " | totale %ds" % (T[k_[-1]] - T["inizio"]), flush=True)
    righe = [x for x in r.stdout.split("\n") if x.strip()]
    for x in righe:
        print("  ", x)
    if not os.path.exists(outm):
        print("   (nessuna mappa nel video: niente PDF MAPPE)")
    mb = os.path.getsize(out) / 1e6
    if mb > 30:
        esito(False, "dispensa di %.1f MB (oltre 30)" % mb)
    if r.returncode:
        esito(False, "controllo duro: " + "; ".join(x.split("  ")[0] + " " + x.split("bloccanti")[-1][:80] for x in righe if not x.startswith("OK")))
    esito(True, "%s | %s" % (os.path.basename(out), " ".join(x.split()[3] + "p" for x in righe if len(x.split()) > 3)))


if __name__ == "__main__":
    main()
