# Correzioni 29/12 · Scienza e cultura dell'alimentazione · «I cereali» · Parte 1 (v2)
Tag `alb-alimentazione-III-IV-lez03`. Sorgente: ultima consegna su `revisione-alb-alimentazione-III-IV-lez03` di Lezioni (file non _vN, sha256 intero f413d242…, durata 3146,967 s = quella dichiarata). Corretti solo i due punti BLOCCANTI di D.md; Parte 2 non toccata.

## Esito
| Punto | Esito |
|---|---|
| 1. Foto del riso (P1 48:55–49:17) | **Corretto** |
| 2. Mappa 3 «Che cosa sono il frumento, gli sfarinati e la molitura?» (P1 32:10–33:23) | **Corretto** (2 schermate, scritte 37–40 px). La mappa intera non c'è più ferma 4 s: vedi sotto |

Durata nuova: **identica**, 94409 fotogrammi = 3146,967 s. Voce e audio: la traccia AAC è copiata byte per byte dall'originale (confronto md5 del flusso audio: identico). **Soste dei quiz invariate**: non serve `soste_…json`; `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json` e `.vtt` sono quelli di prima, validi perché nessun tempo è cambiato.

## 1. Foto del riso
- Causa: le 4 immagini della slide «Classificazione del riso (Unione Europea)» non erano caricate (icona rotta).
- Sorgente: `Lezione.3.-.I.creali.pptx.pdf` (release `alb-alimentazione-III-IV-lez03` su Lezioni), pagina 14: la prof ha **una sola immagine** 571×458 (JPEG, tabella con le 4 foto e le didascalie). Non esistono le 4 foto separate.
- Ho ritagliato le 4 celle fotografiche (bordo bianco originale, grano intero con margine, mai stretch né taglio del soggetto), ingrandite 4× con Lanczos + nitidezza leggera e ridotte a 600×241 (scala uniforme ≈2,2×), con angoli arrotondati e filetto. Le didascalie della slide (già nel video) restano. Sostituite sui fotogrammi 2934,27–2957,20 s (slide intera, prof nel tondo invariata).
- Limite: la foto di partenza è piccola (163 ppi): il miglioramento è un ingrandimento di qualità, non nuova nitidezza. Se la master vuole di più serve un acquerello o la foto originale della prof.

## 2. Mappa 3 (1929,73–2003,20 s)
- Ridisegnata in vettoriale (HTML→PNG a 1920×1080), stesse parole, stessa struttura e stessi colori BES della mappa di prima (centrale pesca, parole chiave paglierino, esempi menta, sequenze celeste), legenda BES in alto a destra, titolo = domanda.
- **Due schermate**: A = «Parametro tecnologico: forza W» e «Tipi di frumento»; B = «Classificazione legale (DPR 187/2001)» e «Processo di molitura». Il centro resta nello stesso posto in entrambe; passaggio A→B con dissolvenza di 0,5 s a 33,9 s (voce in corso, nessun taglio audio).
- Costruzione ramo per ramo sullo stesso tempismo della voce esistente (misurato sui fotogrammi originali): titolo 0,0 · testa ramo 1 a 6,1 s · corpo 9,0 · testa 2 a 21,5 · corpo 23,2 · B: testa 3 a 34,6 · corpo 39,5 · testa 4 a 47,4 · corpo 49,6 · spenta l'evidenziazione a 69,6. Riquadro acceso in giallo con pallino finché la voce parla. La schermata B completa resta ferma gli ultimi 20 s (voce in corso, poi 4 s finali).
- Dimensione testo: titoli dei riquadri 40 px (Bricolage 800), testo 37 px (Figtree), centro 38 px. Legenda e intestazione in alto a 19–22 px, come prima (legenda).
- Struttura del primo riquadro: nel vecchio disegno la lista era spezzata in due colonne e le voci erano in ordine confuso. Ora è su una colonna con rientri: «Indica capacità della farina di:» → «trattenere CO₂», «assorbire liquidi»; «Tipi di farine:» → deboli → biscotti, medie → pane, forti → pizze, speciali → panettoni. Parole identiche, solo l'ordine di lettura. Da confrontare con la mappa originale della prof.
- **Non fatto**: la mappa intera in una sola schermata ferma 4 s. In una schermata le scritte tornerebbero sotto i 34 px (era il difetto). La master decide se vuole una vista d'insieme piccola di 4 s (non l'ho aggiunta per non reintrodurre testo piccolo). La schermata B tutta costruita resta ferma oltre 4 s.
- Nota: la voce tace 2,49 s a 69,3–71,8 s (c'era già prima, sotto 2,5 s).
- Non toccati (fuori dal brief): `Mappe_A4_Lez3.pdf` e `Dispensa_A4_I_cereali.pdf` sul ramo vecchio, che restano con la vecchia mappa/slide. Nel foglio ho visto anche la mappa 1 (7:38) con testo piccolo: non era tra i bloccanti, non toccata.

## Come è stato montato
Ricodificati solo 2 tratti (x264 veryfast CRF 19, stesse opzioni): 1929,73–2003,20 s (mappa) e 2927,70–2961,03 s (slide del riso), da fotogramma chiave a fotogramma chiave. Tutto il resto è copia dei pacchetti originali (confrontati 11 fotogrammi: fuori dai due tratti differenza 0,0). Mux con PyAV: timestamp video e audio identici all'originale, dts strettamente crescenti, 392 keyframe, decodifica completa del file senza errori.

## Controlli
- Fotogrammi 94409 = durata × 30; 1920×1080, 30 fps; peso 175 MB (2 pezzi da 90 MB + sha256 in `SHA256.txt`).
- `controllo_rapido` sul file finale: **ESITO OK** (LUFS −16,2, picco −2,1 dBTP, nessuna pausa muta, nessuna schermata ferma oltre 3 min, nessuna fascia, nessun nome nel piè di pagina). Fatto con la copia `cr_fast.py` della master (OCR a risoluzione ridotta e timeout di 20 s su tesseract): titolo in copertina letto 1/1 parole. Ho guardato il foglio: la slide del riso a 49:10 mostra le 4 foto. I due tratti di mappa non sono nel foglio (cadono tra i fotogrammi): li ho guardati a parte su un foglio dei fotogrammi ogni 4 s.
- Non verificato: lip-sync (audio e video copiati con gli stessi timestamp, non rimisurato), volume (audio invariato, non rimisurato), le voci Kore (invariate), la nuova grafica non è stata riascoltata, pagina 49 della dispensa e Parte 2 (spiegone: non guardato per la stessa slide del riso).
