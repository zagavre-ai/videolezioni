# Chimica Lez. 11 «Coloranti e stampe» · Parte 1 · v3 (correzione 29/12)

## Difetto
BLOCCANTE: segnaposto «acquerello in arrivo: IMG_COPERTINA» in copertina a 0:20–1:00.

## Verifica sul v2 (ricomposto dai pezzi, sha256 9dcd0cae…008a1 = quello dichiarato)
Il segnaposto **c'era ancora**. La copertina vera (0:15–0:20) era già corretta nel v2, ma l'**introduzione della prof (0:20,4–1:00,5, 40 s)** usava la stessa immagine e era stata montata prima che l'acquerello arrivasse: riquadro sfumato con la scritta, per tutti i 40 s. Il controllo aveva ragione. Prova: `prova_v2_0-70s_CON_segnaposto.jpg` (fotogrammi ogni 2 s, 0–70 s del v2).

## Correzione
- Rifatto solo il riquadro dell'immagine nella scena intro (fotogrammi 611–1812, 20,41–60,47 s). Acquerello `IMG_COPERTINA.png` (1376×768, ramo `voci-moda-chimica-III-IV-lez11`) intero: 520×290 px, proporzioni originali (contain, margine bianco, né stirato né tagliato), stessa dissolvenza di entrata di prima, stessa dissolvenza finale. Il resto della scena (titolo, card, tondo della prof, fascia) è il v2 invariato.
- Il riquadro è più piccolo dell'immagine nel disegno originale (lì l'immagine sarebbe finita sotto il tondo della prof): scelto 520 px di larghezza nello spazio libero tra titolo e tondo.
- Ricodificato solo quel tratto (x264 veryfast CRF 19, 1080p30); resto del video e **audio** copiati dal v2 senza ricodifica. Fotogrammi 103153 = v2 (durata 3438,55 s), sfasamento audio/video invariato (start video 0,038 s come nel v2), timeline e scheda invariate (nome file v3).
- Peso 193,6 MB, pezzi da 90 MB, `SHA256.txt`.

## Verificato
- `controllo_rapido.py` sul v3: **ESITO OK** (−16,3 LUFS, picco −2,3 dBTP, nessuna pausa muta oltre 2,5 s, nessun nome nel piè di pagina, titolo 2/2). Foglio guardato.
- Fotogrammi 0–70 s guardati (`prova_v3_0-70s_corretto.jpg`): nessun segnaposto; l'immagine compare e resta fino alla fine dell'intro.
- OCR a campione ogni 6 s su tutto il video (573 fotogrammi): nessuna scritta «in arrivo» / «IMG_».

## Non verificato
Voci, tagli del docente, mappe in pixel (non toccati: invariati rispetto al v2). Ascolto non fatto. Nessun fotogramma tra i campioni a 6 s: un segnaposto più breve di 6 s non sarebbe visto (il resto del video non usa quella scena).

## Per la master
Su Vimeo va sostituito con il v3 (anche il v2 su Vimeo, se è lo stesso del v1, ha il segnaposto). Gli altri punti MIGLIORIA del controllo (sigla finale, immagini piccole, 55:48) non toccati.
