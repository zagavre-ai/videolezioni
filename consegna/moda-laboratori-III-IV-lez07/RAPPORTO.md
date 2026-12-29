# RAPPORTO · Laboratori tecnologici ed esercitazioni · Lez. 7 «Confezionamento» · correzione 29/12 (video `_v3`)

## Fatto
- Difetto: nella dissolvenza a nero finale di ogni domanda restavano la riga verde e «Risposta giusta: X».
- Cause trovate (sul video `_v2`):
  1. gli ultimi 1–3 fotogrammi della dissolvenza (luminosità sotto circa 10%) non erano stati ricostruiti: la soglia di differenza era fissa (22 livelli) e al buio nessuna differenza la superava, quindi il fotogramma originale con la risposta restava;
  2. le dissolvenze finiscono 2–3 fotogrammi dopo il bordo scheda della timeline (Q2, Q3, Q4, Q5, VER): quei fotogrammi erano fuori dalla zona trattata;
  3. nei fotogrammi scuri la correzione dello sfondo (polinomio sui bordi) sbagliava e lasciava tinte verdi.
- Rifatto per **tutte le 35 schede** (Parte 1: Q1–Q3 = 15; Parte 2: Q4, Q5 = 10 + VER_01…VER_10 = 10; la scheda intro della verifica non ha risposte):
  - ripartendo dai fotogrammi **originali** (`p1`/`p2`, v1 consegnata), ogni fotogramma dalla rivelazione fino al nero finale è ricostruito dal fotogramma neutro (nessuna risposta) moltiplicato per la luminosità misurata sul fotogramma originale (stessa curva del fade, misurata sulla parte alta della scheda), con sfondo animato continuo (correzione lenta dello sfondo calcolata sui pixel non toccati dalla rivelazione);
  - la fine della scheda si riconosce dal primo fotogramma nero, non dai tempi della timeline.
- **Audio invariato**: copiato senza ricodifica, md5 del flusso audio uguale a `_v2` (Parte 1 `9220fb75…`, Parte 2 `64b6b444…`).
- Durata e fotogrammi invariati: Parte 1 **83 699** fotogrammi, 2789,967 s; Parte 2 **88 925**, 2964,167 s (contati sul file). Tempi regolari a 1/30 s.
- Ricodifica: **Parti intere** (x264 veryfast CRF 19, 1920×1080, 30 fps, AAC 192k 48 kHz copiato). Il montaggio per pezzi in copia non è riuscito senza sfasare i timestamp (B-frame), quindi una sola codifica per Parte.
- `scheda_pubblicazione_ParteN.json` e `timeline_ParteN.json` rigenerati sul video finale (durata misurata sul file: 2789,97 e 2964,17 s; tempi invariati). `.vtt`, dispense, mappe, `compiti.json` non toccati (restano quelli del ramo di Lezioni).
- Non toccata la riga finale dei compiti P2 49:20 (miglioria).

## Verificato (con numeri)
- Scansione di **ogni fotogramma a 30 fps** dall'inizio di ogni scheda (−2 fotogrammi) a +8 fotogrammi dopo la fine, 35 schede: **P1 4 170 fotogrammi, P2 6 280 fotogrammi**.
  - Rilevatore di tinta verde sulla zona sotto la domanda (medie a blocchi 8×8, scalato sulla luminosità): nelle schede **massimo 20 blocchi (P1) e 10 (P2)**; nei `_v2` i fotogrammi con residuo davano 3 600–4 600 blocchi (calibrazione). Dentro le schede **0 fotogrammi sopra soglia**. (Due fotogrammi pre-scheda della pillola di ripasso, 12133 e 82197, hanno verde del loro contenuto: non sono schede quiz.)
  - OCR (tesseract) su ogni fotogramma dalla finestra di rivelazione (striscia in basso a sinistra, schiarita fino a ×24): **0 occorrenze** di «Risposta/giusta» (nei `_v2` la rileva sull'ultimo fotogramma di Q1).
  - Fotogramma 62068 (P1, k = 0,15) guardato schiarito ×12 e ×16: nessuna riga verde né scritta; la prima versione di questa correzione lasciava un filo verde in fondo (errore dello sfondo al buio), corretta.
- `controllo_rapido.py`: Parte 1 **ESITO OK**, Parte 2 **ESITO OK** (−16,2 e −16,1 LUFS; picchi −3,1 e −3,8 dBTP; nessuna pausa muta, fascia o schermata ferma; titolo letto). Fogli guardati: schede quiz/verifica blu a tutto schermo, opzioni tutte uguali.
- Fuori dalle schede i fotogrammi coincidono con l'originale: 98 (P1) e 106 (P2) campioni a intervalli e ai bordi, differenza media ≤ 1,7 livelli su 255; le differenze di 8–11 livelli sono solo dentro le schede (risposta tolta).

## Non verificato
- Non ho guardato a occhio ogni fotogramma: i controlli sono i rilevatori sopra (blocchi verdi + OCR) e i fotogrammi citati. Il controllo non è stato fatto da un agente separato.
- Ricodifica di seconda generazione sulle schede (originale → pezzo → codifica finale): a ingrandimento forte restano tracce di compressione e lievi differenze dello sfondo ricostruito tra domanda e opzioni.
- Sincronia audio/video misurata solo sui timestamp (audio copiato, video a tempi regolari da 0): non ho riascoltato né ricontrollato le labbra.
- Pronuncia, sottotitoli, dispense: non toccati e non ricontrollati. Miglioria glossario P2 44:42 non toccata.
