# RAPPORTO · Storia dell'arte V · «Simbolismo e Art Nouveau» · Parte 1 · v4

File: `Storia_arte_V_Lez6_Parte1_1080p_v4.mp4` (4 pezzi da 90 MB, sha256 in `.sha256`; 1920×1080, 30 fps, 105093 fotogrammi = 3503,1 s, 359 MiB). Parte di partenza: v3 (3503,13 s). Rifatte **solo** le due scene delle mappe (3088,7–3388,9 s); tutto il resto è copiato dal v3 senza ricodificare (taglio sui fotogrammi chiave 3088,7 e 3388,9 s). Durata, timeline, scheda di pubblicazione e sottotitoli invariati; **soste invariate** (`soste_storia-arte-V-lez06-p1.json`, copiato tale e quale): Q1 679,5 · Q2 1258,0 · Q3 1924,6 · Q4 2524,5 · Q5 2941,5 · VF 3390,7.

## Correzioni 29/12
**[BLOCCANTE] P1 54:23–56:23 · mappe «Che cos'è l'Art Nouveau?» e «Come si sviluppa l'Art Nouveau?»: illeggibili, tagliate ai bordi, titolo sovrapposto.**
- Le due mappe sono ridisegnate in vettoriale **per pagine/schermate intere**: ogni schermata sta per intero nell'inquadratura 1920×1080, **niente zoom, niente scorrimento, niente riquadri tagliati**. Scritte **36 px** (etichette delle frecce e didascalie 34 px, titolo 52 px), niente sotto i 34 px. Titolo = domanda del docente, legenda BES in alto a destra (pesca centrale, celeste date e sequenze, paglierino parole chiave, menta esempi e opere, lilla conseguenze), testo blu notte, bordi pieni. La mappa non scivola più sotto il titolo.
- **Stesse parole, stesse frecce, stessa struttura** del v3 (controllo automatico: tutti i riquadri e tutte le frecce delle definizioni sono presenti, nessuno in più). Etichette delle frecce come prima («che», «ma», «la creazione della», «la nascita della», «Tra il 1898 e il 1899», «affinché», «In linea con questo movimento», «caratteristiche», «l'Art Nouveau», «maggiori architetti», …).
- **Costruzione ramo per ramo sulla voce Kore già nel v3** (M1_MAPPA e M2_MAPPA, audio del v3 riusato, non rigenerato): i tempi di ogni riquadro sono quelli del v3 (allineati alla voce). Riquadro letto acceso in giallo finché la voce parla; la freccia si disegna con il riquadro. **Dichiarato: la costruzione è divisa in pagine**, perché a schermo intero con scritte ≥ 34 px non entrano 58 riquadri:
  - M1 (6 pagine, nell'ordine di lettura della voce): 1 nascita e diffusione (Art Nouveau → movimento → Francia → i 6 Paesi); 2 Vienna (Secessione viennese → culla → 2 avvenimenti → Kunstgewerbeschule / Secession → Palazzo); 3 caratteristiche («i seguaci…», elenco, «coinvolge ogni settore»); 4 settori ed esempi con le 4 immagini; 5 i presupposti (fino a «gli oggetti industriali sono tutti uguali»); 6 la risposta di Morris (fino a «i seguaci dell'Art Nouveau…»).
  - M2 (5 pagine): 1 nascita, nomi nei Paesi, massificazione, Morris; 2 caratteristiche ed esponenti con Guimard e Gaudí; 3 Secessione (Kunstgewerbeschule, Ver Sacrum, Wiener Werkstätte); 4 associazione, esponenti, caratteristiche; 5 le quattro opere.
  - A ogni cambio pagina il riquadro padre già letto resta come «contesto» (stessa posizione relativa, senza evidenziazione) così la freccia non perde l'origine. Dissolvenza di 0,35 s fra pagine, sempre dentro la voce (mai su una pagina muta).
  - **Mappa intera finale: omessa** (a 34 px non entra su uno schermo). Ogni pagina resta intera e ferma dopo l'ultimo riquadro; l'ultima pagina di ciascuna mappa resta ferma 2,4 s dopo la fine della voce (massimo 4 s richiesto).
- **Pause mute:** nel v3 c'erano 2 pause mute oltre 2,5 s a fine mappa (3262,3–3265,5 = 3,1 s e 3386,0–3389,0 = 3,0 s). Aggiunto `trans.wav` (0,8 s, ultimi 1,0 s di ciascuna mappa) senza cambiare la durata: pausa più lunga ora **2,0 s**. Resto dell'audio identico al v3 (decodificato e ricodificato AAC 192k 48 kHz, nessun taglio).
- Codifica delle scene nuove: x264 veryfast CRF 21, senza B-frame, 1 riferimento (stesso profilo del resto del video, per l'unione senza ricodifica).

## Misure (`controllo_rapido.py` arrivato in fondo)
ESITO **OK** · 1920×1080 30/1 · peso 359 MiB (< 400) · −16,5 LUFS · picco −1,3 dBTP · **pause mute oltre 2,5 s: nessuna** · nome del docente nel piè di pagina: nessuno · schede con fasce: nessuna · schermate uguali oltre 3 min: nessuna · titolo in copertina 3/3 parole. Foglio fotogrammi guardato: mappe con legenda e riquadri interi. Fotogrammi = durata × 30 = 105093.
Guardati a vista: tutte le 11 pagine in stato finale (nessuna sovrapposizione di riquadri, nessuna freccia che attraversa altri riquadri, tutto dentro 60–1860 px) e fotogrammi della scena a 17 istanti (inizio, metà e fine pagina, passaggi pagina, passaggio alla verifica).

## Non verificato / residui
- Voce, sincronia e sottotitoli delle mappe: non riascoltati né ritrascritti (audio identico al v3, tempi riusati).
- LUFS/timbro dell'intero video non rimisurati con il metodo −9/−20 dB (resto identico al v3).
- Immagini nelle mappe: le stesse del v3 (ricavate dai PDF delle mappe, fino a 1400 px; Toulouse-Lautrec e Mucha piccole: 444 e 512 px, mostrate a 200 px di altezza).
- Il **PDF delle mappe** (A4) e la dispensa non sono toccati (fuori dal punto).
- Piè di pagina «Pagina 1» e sigla finale: invariati (migliorie, non toccate).
- Sorgenti: `sorgenti_mappe_v4/` (layout4.py = posizioni, tpl4.html, build4.py, render4.js; le immagini sono quelle di `sorgenti_mappe_v3`).
