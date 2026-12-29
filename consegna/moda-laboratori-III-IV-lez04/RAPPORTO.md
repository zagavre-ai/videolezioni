# RAPPORTO · Laboratori tecnologici ed esercitazioni · Pantalone · Parte 1 · v2 (correzione 29/12)

## Fatto
- Tolta dalla Parte 1 la scheda «Verifica finale» (con la sua voce «Ora la verifica finale… almeno l'80%») e il passaggio che la precedeva. Ora: Ripasso finale → dissolvenza (nero) → sigla finale con diritti, come prima.
- Tagli esatti, senza ricodificare: video copiato tra due fotogrammi: ultimo tenuto = fotogramma 80597 (2686,567 s = 44:46,567, minimo nero della dissolvenza, dopo la fine del ripasso); primo ripreso = fotogramma 80943 (2698,100 s = 44:58,100, inizio della sigla finale, fotogramma chiave). Tolti 345 fotogrammi (11,5 s).
- Audio: tagliato negli stessi punti, tutti in silenzio digitale (ripasso finisce a 44:45,5; la voce tolta e il suo jingle sono interamente nel pezzo tolto). Nessuna parola del docente toccata (il pezzo tolto è solo voce Kore + jingle).
- Silenzio più lungo al punto di taglio: 1,41 s (da 44:45,5 a 44:46,9, inizio del jingle della sigla). Nessuna pausa muta oltre 2,5 s.
- Sottotitoli: tolti i 2 blocchi della scheda tolta (545 e 546). Il resto non si sposta (sono tutti prima del taglio).
- `scheda_pubblicazione_Parte1_v2.json`: `durata_s` = 2691,62; tolta la chiave `verifica` (10 domande). Le domande sono salvate in `verifica_P1_rimossa_domande.json`.
- `timeline_Parte1_v2.json`: tolto VER; FIN parte a 2686,59.

## Misure sul video finale (`Laboratori_Lez4_Parte1_1080p_v2.mp4`)
- Fotogrammi 80748 = 2691,60 s × 30 (video 2691,600 s; audio 2691,625 s). Prima: 81093.
- **Nuova durata Parte 1 per la pagina: CFG.dur = 2691,62 s** (prima 2703,12).
- 1920×1080, 30 fps, x264/AAC 192k 48 kHz come l'originale; peso 154 MB (161,9 MB sul disco); volume −16,0 LUFS, picco −2,6 dBTP (controllo_rapido).
- Pezzi da 90 MB e sha256 in `SHA256.txt` (la ricomposizione con cat torna alla somma del file intero).
- `controllo_rapido.py` (tesseract acceso): **ESITO OK**; ho guardato il foglio e i fotogrammi del passaggio (ripasso → nero → sigla, 2 fotogrammi al secondo).
- Soste Q1–Q4 (14:31, 25:10, 36:54, 43:22) invariate: sono prima del taglio. Fotogrammi a stop.t e +2 s guardati: sempre la scheda «Quiz» dell'argomento giusto. Nessun json delle soste da scrivere.
- Tutto prima del taglio è identico: i fotogrammi decodificati fino a 44:46,5 hanno la stessa somma di controllo dell'originale; l'audio fino a 44:40 ha la stessa somma.

## Non verificato / da sapere
- Non ho riascoltato la sigla finale intera; sincronia della sigla: stesso scarto dall'inizio del fotogramma (jingle a +0,25 s) come prima.
- Il «trans.wav» non è stato aggiunto prima della sigla finale: come prima, il passaggio Ripasso → sigla è una dissolvenza e basta (nell'originale la scheda Verifica → sigla era uguale).
- **Per la master:** la Parte 2 chiude con una verifica di 5 domande (`verifica` della sua scheda); le 10 domande della Verifica di Parte 1 (`verifica_P1_rimossa_domande.json`) ora non sono in nessuna Parte. La prof ne ha 15 su tutta la lezione. Decide la master dove metterle.
- Parte 2 non toccata. Dispensa e mappe non toccate. Non ho nuove consegne di Parte 2 né di dispensa su questo ramo.
