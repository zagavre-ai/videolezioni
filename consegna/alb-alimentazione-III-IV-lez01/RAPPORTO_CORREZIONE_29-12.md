# Alimentazione 1 · Parte 2 · Correzioni 29/12 (v2)

Video: `Scienza_alimentazione_Lez1_Parte2_1080p_v2.mp4` (a pezzi da 90 MB, SHA256.txt). Durata 2290,6 s, 68718 fotogrammi (= durata × 30), identica a prima. Audio copiato bit a bit dall'originale (stessa traccia AAC). Le soste in pagina non cambiano (VF 2178 s): nessun `soste_*.json`.

## Corretto
1. **Spiegone 01:35–02:10** (da 1:11 in poi): la 5ª card («Il fabbisogno energetico (FE)…») era tagliata sotto il piè di pagina. Ora le card sono su due schermate: card 1–3 come prima; da 71,0 s passano a «card 4 e 5» (dissolvenza 0,5 s), testo 34 px come prima, card 5 intera su 3 righe, piè di pagina visibile. Massimo 3 card per schermata. Immagini a destra, voce e tempi di accensione identici all'originale.
2. **Ripasso finale 35:16–35:24** (2072–2124 s): 8 righe tutte intere in una sola schermata (testo 34 px, riga 76 px, passo 90 px), piè di pagina libero. Righe accese con la voce (inizio della voce misurato sull'audio; prima si accendevano 0,5–2,8 s in anticipo). L'8ª riga: «Gli enti dell'alimentazione» (testo preso dal rapporto del controllo; nella dispensa A4 la riga manca perché era tagliata anche lì: da ricontrollare dalla master).
3. Stessa grafica blu animata (sfondo ricostruito dal fotogramma originale), stessi font (Figtree), colori e bordo giallo.

## Tecnica
Ricodificati solo i tratti 65,13–113,07 s e 2068,00–2123,97 s (x264 veryfast CRF 19, GOP chiusi, da keyframe a keyframe); il resto del video è copiato senza ricodifica (verificato: fotogrammi identici fuori dai due tratti). Decodifica completa senza errori.

## Non verificato / note
- Dispensa A4 Parte 2 e VTT non rifatti (voce e tempi uguali; la dispensa ha ancora il ripasso finale con 7 righe tagliate: se serve, va rifatta).
- Durata di flusso video nel contenitore 2290,533 s (ultimo fotogramma senza durata); durata del file 2290,602 s.
- Timeline e scheda_pubblicazione invariate (scene e durate identiche).
- Controllo rapido (copia con OCR leggero e timeout, macchina sotto carico): ESITO OK, LUFS -16,7, picco -3,6 dBTP, nessuna pausa muta, nessun nome docente nel piè di pagina, nessuna scheda con fasce. Titolo in copertina: OCR «2/3 parole» (copertina non toccata).
