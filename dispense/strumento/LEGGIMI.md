# Strumento comune delle dispense · prof. Mazzotti (M1 + M2) · versione 01/01/2027

Un solo strumento per tutte le materie del prof. Mazzotti. Le copie `*_M2.py` e `strumento_M2/` sono state unite qui
e tolte: le 30 correzioni di M2 (NOTE_M2.md) sono dentro `dispensa_mazzotti.py`, più le correzioni chieste dopo il
controllo indipendente del 01/01 (RAPPORTO_controllo_M1.md).

Una Parte, dall'inizio alla fine (scarica da Vimeo, timeline, impagina, controllo duro):

    nice -n 10 python3 dispense/strumento/fai_parte.py <tag> --pagine <checkout gh-pages>/videolezioni \
        --dest <cartella> --lavoro /tmp/lavoro [--materia "Storia V"] [--video file.mp4] [--tieni]

## Regole applicate (01/01)
1. **Docente**: si toglie SOLO nelle schermate del docente (pezzi D della timeline), SOLO nel rettangolo fisso del
   riquadro 4:3 + fascia + ombra (x 1394-1895, y 130-620 su 1920x1080) e solo se la fascia gialla c'è. Nessuna
   ricerca di pelle o colori. Animazioni, ripassi, mappe, titoli: non si toccano.
2. **Dipinti e foto mai alterati**: la normalizzazione delle card (card tutte uguali) lavora solo su slide e schede
   di testo, e le zone con immagini (componenti con molti colori) restano identiche all'originale. Le card «accese»
   si ridisegnano solo se dentro sono chiare (mai sopra pannelli colorati o immagini).
3. **Fotogramma giusto**: il fotogramma 1 fps i è al tempo i+0,5 s (prima si estraeva 0,5 s prima: dissolvenze);
   si prende solo un fotogramma uguale a quello di un secondo prima (fermo). Cambio di slide anche quando cambiano
   le immagini allo stesso posto. Una pagina contenuta (testo) in una pagina vicina (6 prima/6 dopo) si toglie.
4. **Via** quiz, verifica, sbarramento, «Fine della lezione/parte», «Grazie…», «Ci vediamo…», sigla, titoli
   sovrapposti al quiz, pagine uguali alla copertina del video, titoli di mappa senza mappa.
5. **Compiti**: un fotogramma ogni 3 s nel pezzo dei compiti; per ogni «Compito N» resta l'ultima pagina che lo
   mostra; esclusi da tutti i filtri dei doppioni.
6. **Copertina** sempre disegnata (logo, MATERIA · VIDEOLEZIONE, titolo, argomenti), mai un fotogramma. PDF MAPPE:
   stessa copertina + «MAPPE».
7. **Mappe**: cercate in tutto il video (fondo bianco + riquadri pastello, momenti fermi ≥ 2 s, legenda all'OCR);
   di ogni mappa resta la versione più completa e senza riquadro acceso; titolo = la domanda in alto.
8. **Indici** «Argomenti» e «Mappe»: numeri di pagina giusti (corpo da pagina 3).
9. **Testo del libro minuto**: dopo la pagina, il ritaglio ingrandito a tutta pagina.
