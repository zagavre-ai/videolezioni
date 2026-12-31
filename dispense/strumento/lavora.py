#!/usr/bin/env python3
"""Fa le dispense di una lezione (tutte le Parti) partendo dal ramo revisione-<tag>.

Uso: python3 lavora.py <tag> [--lavoro DIR] [--tieni]
Scarica dal ramo solo video (a pezzi), timeline e scheda_pubblicazione, unisce i pezzi,
lancia dispensa.py per ogni Parte, scrive i PDF in dispense/<materia>/ e cancella il video.
Prima va fatto: git fetch --filter=blob:none origin '+refs/heads/revisione-*:refs/rev/*'
"""
import argparse, json, os, re, shutil, subprocess, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CARTELLE = {"letteratura-V": "Letteratura italiana V anno", "storia-V": "Storia V anno", "storia-III": "Storia III anno",
    "storia-arte-V": "Storia dell'arte V anno", "psicologia-I-II": "Psicologia I + II anno", "scienze-umane-III-V": "Scienze umane - triennio",
    "moda-chimica-III-IV": "Chimica applicata e nobilitazione dei materiali per i prodotti della moda",
    "moda-tecnologie-III": "Tecnologie dei materiali e dei processi produttivi e organizzativi della moda",
    "moda-economia-III-IV": "Economia e marketing delle aziende della moda", "moda-laboratori-III-IV": "Laboratori tecnologici ed esercitazione",
    "moda-ideazione-III-IV": "Ideazione, progettazione e industrializzazione dei prodotti di moda",
    "alb-cucina-III-IV": "Laboratori dei servizi enogastronomici - settore cucina",
    "alb-alimentazione-III-IV": "Scienza e cultura dell'alimentazione", "diritto-4222": "Diritto"}
GITDIR = os.environ.get("DISPENSE_GITDIR", "/home/user/rv")
DEST = os.environ.get("DISPENSE_DEST", "/home/user/dp")
STRUM = os.path.join(REPO, "dispense", "strumento", "dispensa.py")


def git(*a, **k):
    return subprocess.run(["git", "--git-dir", GITDIR] + list(a), capture_output=True, text=True, **k)


def elenco(tag):
    return [n for n in git("ls-tree", "-r", "--name-only", "refs/rev/" + tag).stdout.split("\n") if n]


def versione(n):
    m = re.search(r"_v(\d+)", os.path.basename(n))
    return int(m.group(1)) if m else 0


def prefisso_comune(a, b):
    a, b = a.split("/"), b.split("/")
    k = 0
    while k < min(len(a), len(b)) and a[k] == b[k]:
        k += 1
    return k


def trova(tag):
    """-> {parte: (base_video, [pezzi], timeline, scheda)}"""
    nomi = elenco(tag)
    video = {}
    for n in nomi:
        m = re.match(r"(.*?\.mp4)\.(part[e]?[-_]?\d+|parti?\d*|\d+\.part)$", n)
        if not m or "Preparazione" in n:
            continue
        pm = re.search(r"_Parte(\d+)", os.path.basename(n))
        if not pm:
            continue
        video.setdefault((int(pm.group(1)), m.group(1)), []).append(n)
    per_parte = {}
    for (parte, base), pezzi in video.items():
        # per ogni Parte: la versione più alta, a parità la cartella più recente (ordine alfabetico)
        chiave = (versione(base), base)
        if parte not in per_parte or chiave > per_parte[parte][0]:
            per_parte[parte] = (chiave, base, pezzi)
    ris = {}
    for parte, (_, base, pezzi) in per_parte.items():
        def cerca(prefisso):
            c = [n for n in nomi if re.search(r"(^|/)%s_Parte%d(_v\d+)?\.json$" % (prefisso, parte), n)
                 or re.search(r"(^|/)%s_Parte%d(_v\d+)?\.json$" % (prefisso, parte), n)]
            c = [n for n in c if "raw" not in n]
            if not c:
                return None
            c.sort(key=lambda n: (prefisso_comune(n, base), versione(n)), reverse=True)
            return c[0]
        tl, sc = cerca("timeline"), cerca("scheda_pubblicazione")
        def num(n):
            return [int(x) for x in re.findall(r"\d+", os.path.basename(n).split(".mp4.")[-1])] or [0]
        ris[parte] = (base, sorted(pezzi, key=num), tl, sc)
    return ris


def estrai(ref_path, dest):
    with open(dest, "wb") as f:
        subprocess.run(["git", "--git-dir", GITDIR, "cat-file", "blob", ref_path], stdout=f, check=True)


def pulisci(s):
    return re.sub(r"[^\w\-]+", "_", s, flags=re.U).strip("_")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tag"); ap.add_argument("--lavoro", default="/tmp/dispense_lavoro")
    ap.add_argument("--tieni", action="store_true"); ap.add_argument("--parte", type=int)
    a = ap.parse_args()
    ref = "refs/rev/" + a.tag
    w = os.path.join(a.lavoro, a.tag)
    os.makedirs(w, exist_ok=True)
    gruppi = trova(a.tag)
    if not gruppi:
        print("NESSUN VIDEO", a.tag); return 2
    esito = 0
    for parte, (base, pezzi, tl, sc) in sorted(gruppi.items()):
        if a.parte and parte != a.parte:
            continue
        if not tl or not sc:
            print("MANCA timeline/scheda per Parte", parte, tl, sc); esito = 3; continue
        wp = os.path.join(w, "P%d" % parte); os.makedirs(wp, exist_ok=True)
        vid = os.path.join(wp, "v.mp4")
        with open(vid, "wb") as out:
            for pz in pezzi:
                subprocess.run(["git", "--git-dir", GITDIR, "cat-file", "blob", ref + ":" + pz], stdout=out, check=True)
        estrai(ref + ":" + tl, wp + "/timeline.json"); estrai(ref + ":" + sc, wp + "/scheda.json")
        S = json.load(open(wp + "/scheda.json"))
        materia = S["materia"]
        titolo = re.sub(r"\s*·\s*Parte\s*\d+\s*$", "", S["titolo"]).strip()
        mt = re.match(r"(.*)-lez(\d+)", a.tag)
        cart = os.path.join(DEST, "dispense", CARTELLE.get(mt.group(1), pulisci(materia.split(" ")[0])))
        os.makedirs(cart, exist_ok=True)
        nome = "lez%02d_Parte%d_%s" % (int(mt.group(2)), parte, pulisci(titolo))
        out = os.path.join(cart, nome + "_dispensa.pdf"); outm = os.path.join(cart, nome + "_dispensa_MAPPE.pdf")
        r = subprocess.run([sys.executable, "-I", STRUM, "--video", vid, "--timeline", wp + "/timeline.json",
                            "--scheda", wp + "/scheda.json", "--materia", materia, "--titolo", titolo,
                            "--out", out, "--mappe-out", outm, "--lavoro", wp + "/L"],
                           capture_output=True, text=True)
        open(wp + "/log.txt", "w").write(r.stdout + r.stderr)
        print("Parte", parte, "rc", r.returncode, os.path.basename(out), "|", (r.stdout.strip().split("\n") or [""])[-1][:120])
        if r.returncode:
            print(r.stderr[-600:]); esito = 4
        else:      # controllo duro obbligatorio: senza OK il PDF non si consegna
            ctrl = os.path.join(os.path.dirname(__file__), "controllo_dispensa.py")
            for f in (out, outm):
                c = subprocess.run([sys.executable, ctrl, f, "--foglio", os.path.join(DEST, "fogli")], capture_output=True, text=True)
                print("CONTROLLO", c.stdout.strip().split("\n")[-1][:200])
                if c.returncode:
                    ko = os.path.join(DEST, "da_correggere"); os.makedirs(ko, exist_ok=True)
                    shutil.move(f, os.path.join(ko, os.path.basename(f))); esito = 5
        if not a.tieni:
            shutil.rmtree(wp, ignore_errors=True) if r.returncode == 0 else None
    return esito


if __name__ == "__main__":
    sys.exit(main())
