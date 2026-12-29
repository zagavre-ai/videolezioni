# Correzioni 29/12 · Cucina 10 «Il ristorante» (alb-cucina-III-IV-lez10)
Sorgente: ramo `revisione-alb-cucina-III-IV-lez10` di Lezioni (consegna del 28/12, nessun _vN). Uscita: file `_v2`, Parte 1 e Parte 2.

## 1. Risposte in verde nelle schede domande (BLOCCANTE) · CORRETTO
- Rilevate e corrette **tutte le 30 schede domande**: P1 Q1–Q3 (15 schede), P2 Q4–Q5 (10) e verifica (20 domande, 20 schede). In ogni scheda ho individuato (pixel verdi + salto del fotogramma) il fotogramma della rivelazione, l'ho sostituito fino a fine scheda con il fotogramma **prima** della rivelazione (domanda con le opzioni tutte uguali, senza evidenziazione, spunta o «risposta giusta») e ho rifatto la dissolvenza a nero di 8 fotogrammi, uguale all'originale. Stessa tecnica di Cucina 8.
- Durata, voci e jingle quiz (+0,5 s) **identici** nelle Parti toccate dal solo punto 1: i tempi di tutte le schede non cambiano.
- Verifica: scansione dei pixel verdi (480×270, 3 fps) su tutte le schede domande dei due video: **0 fotogrammi con verde** (sull'originale: P2 verifica 275 fotogrammi su 1446 con verde). Individuazione a 30 fps: 15 rivelazioni in P1 (5+5+5), 30 in P2 (5+5+20).
- Controllo a campione sul video finale contro l'originale (87 fotogrammi in P1, 102 in P2, più il fotogramma prima di ogni rivelazione): uguali fuori dalle schede tolte di verde; tempi (pts) di ogni fotogramma controllato uguali all'originale (in P2 dopo il taglio: −2,5 s).
- Non toccato (miglioria): nell'ultima domanda della verifica l'opzione F esce dal fondo; non ho rifatto la scheda.

## 2. P2 43:35, fine del pezzo D5_6 (BLOCCANTE da riascoltare) · VERO, CORRETTO
- Vero: il pezzo finiva con «…e anche i costi perché. Queste sono due sezioni» e la voce continuava (energia ancora piena a 2614,80 s, dissolvenza dentro il parlato). Trascrizione (Whisper small su 4 finestre diverse): una sola frase lunga «Infine abbiamo visto quali possono essere le attrezzature utili a noi per la gestione idonea della produzione del piatto in modo tale da abbattere gli sprechi e anche i costi, perché questi sono due [sezioni…]». La frase «Infine…costi.» finisce a 2612,31 s; «perché…» comincia dopo una pausa di ~0,1 s (2612,36–2612,40).
- Non c'è il materiale originale della docente per far finire la frase (release alb-cucina-III-IV-materiale non esiste su Lezioni; nessun file sorgente nel ramo). Via scelta: **chiudere il pezzo alla fine della frase intera «…abbattere gli sprechi e anche i costi.»**, senza aggiungere né cambiare parole. Tolte solo le parole «perché. Queste sono due sezioni» (frase non finita).
- Montaggio: taglio a 2612,37 s (video e voce); dissolvenza audio di 110 ms (ampiezza negli ultimi 50 ms prima del taglio 0,006 < 0,03); dissolvenza a nero video di 8 fotogrammi da 2612,31; poi si riprende dal nero della scheda seguente (tolti 75 fotogrammi = **2,5 s** esatti di video e di audio; dopo il taglio 0,09 s di silenzio digitale, come nell'originale). L'audio della Parte 2 è stato rigenerato in AAC 192k 48k stereo (decodifica con i tempi del file, controllata per correlazione: scarto 0 campioni prima e dopo il taglio, −2,5 s dopo).
- **La Parte 2 dura ora 3593,97 s (era 3596,47): −2,50 s.** Tutto quello che viene dopo 43:35 si sposta di −2,5 s.

## Soste per la pagina (cambiano solo in P2)
- `soste_alb-cucina-III-IV-lez10-p1.json`: Q1 1668,01 · Q2 4312,88 · Q3 5408,43 (**uguali a prima**).
- `soste_alb-cucina-III-IV-lez10-p2.json`: Q4 1318,39 (uguale) · **Q5 2749,90 (era 2752,40)** · **VF 3017,21 (era 3019,71)**. Verificate con un fotogramma: scheda blu «Quiz · Innovazione…» a 2748,1 e «Verifica di sbarramento» a 3015,4; scatto +1,8 s.
- Durate: P1 **5542,73 s** (invariata), P2 **3593,97 s**. La pagina e Vimeo di P2 vanno aggiornati.

## File
`..._Lez10_Parte{1,2}_1080p_v2.mp4.parte_NN` (pezzi da 90 MiB) + `.sha256` (pezzi e file intero), `.vtt` (P2: cue «…costi» chiuso a 43:32,37, cue «Queste sono due sezioni» tolto, resto spostato di −2,5 s), `timeline_ParteN.json` e `scheda_pubblicazione_ParteN.json` (P2: D5_6 −2,5 s e tutto il seguito −2,5 s; durata misurata sul file), foglio dei fotogrammi e json di `controllo_rapido.py` (versione con OCR a tempo limite: l'OCR del titolo in copertina è rimasto «non letto»; titolo guardato sul foglio: copertina «Il ristorante»).

## Controlli
- Parte 1: ESITO OK (−16,3 LUFS, picco −2,9 dBTP, nessuna pausa muta, 1920×1080 30 fps, 274 MB, fotogrammi 166272 = originale).
- Parte 2: ESITO OK (−16,6 LUFS, picco −2,1 dBTP, nessuna pausa muta, 1920×1080 30 fps, 224 MB, fotogrammi 107807 = originale −75).
- Tempi: la tabella dei tempi dei fotogrammi di P1 è uguale all'originale su tutti i 166272 fotogrammi (scarto massimo 0,00003 s); in P2 uguale fino a 2612,31 s e −2,5 s dopo (campione di 102 fotogrammi).

## NON verificato / note
- Non ho **ascoltato** il taglio: la scelta della fine frase è fatta su energia, silenzi e trascrizione automatica. La master/Sara può riascoltare P2 a 43:32.
- Sincronia labbra/voce non misurata a strumento (i tempi video e audio sono uguali a quelli di prima, tranne lo spostamento di −2,5 s uguale per voce e video).
- Migliorie del controllo D (card tagliate, legenda BES, mappe piccole, «Pagina N», opzione F) **non toccate**, come richiesto.
- Nota sul file originale: l'audio delle Parti consegnate il 28/12 ha 63 pacchetti AAC di durata 1 campione (giunture di codifica); nel file P2 nuovo l'audio è stato ricodificato in un unico flusso pulito. Nel file P1 l'audio è quello originale, copiato.
