# Cucina 2 «Prodotti ittici» · correzione 29/12 (bloccanti AP4 P1 e AP6 P2)

Sorgenti: P1 = `_v2` (sha ce2253ec…, 2254,7 s, ricomposto dai pezzi del ramo revisione); P2 = video del ramo (sha 275d91d5…, 2796,1 s).

- **P1 AP4 (36:20–36:55)**: IMG_mercato_ittico mostrata dalla comparsa del pannello (~2180,0 s) fino alla card «Poi c'è l'acquacoltura…» (2196,9 s); lì dissolvenza 0,25 s e ricompaiono le gabbie, che restano nella seconda metà. Sostituito solo il pannello immagine (scheda 1030×575 nel riquadro interno 1033×580).
- **P2 AP6 (16:18–16:40)**: IMG_anisakis dall'apertura del pannello (dissolvenza 0,25 s, ~977,8 s) fino alla card «Come ci si protegge?» (987,77 s), poi dissolvenza 0,25 s sull'immagine di conservazione (sardine/sottovuoto), invariata.
- Proporzioni: sorgente 1376×768 (1,7917) → 1030×575 (1,7913): contain, nessuna deformazione né taglio, margine nel riquadro.
- Ricodificati solo P1 2177,5–2202,5 s (750 fotogrammi) e P2 977,5–994,17 s (500 fotogrammi): x264 veryfast CRF 19, yuv444p High 4:4:4, GOP chiusi sui keyframe; il resto è copia di flusso identica. Audio copiato: md5 del flusso AAC identico all'originale in entrambe le Parti.
- Durata e fotogrammi identici: P1 2254,7 s / 67641; P2 2796,1 s / 83883. **Nessun file soste_ nuovo**; .vtt, quiz, soste invariati. timeline e scheda_pubblicazione = quelli di prima (stessi tempi), rinominati.
- File: `Cucina_Lez2_Parte1_1080p_v3.mp4.parte_00/01`, `Cucina_Lez2_Parte2_1080p_v2.mp4.parte_00/01`, `SHA256.txt` (anche file interi).
- Non verificato: ascolto/rivisione dell'intero video; controllo guardato a campione su 8 fotogrammi (prima/dopo dissolvenze). controllo_rapido: vedi file json (secondo push).
