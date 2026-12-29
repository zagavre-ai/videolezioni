# Letteratura italiana V · Lezione 8 · Parte 2 · Rapporto di revisione

File nuovo: **Letteratura_Lez8_Parte2_1080p_v2.mp4** (a pezzi da 90 MB: `.parte_00`, `.parte_01`; sha256 del file intero in `.sha256`, dei pezzi in `.pezzi.sha256`). Ricomporre con `cat Letteratura_Lez8_Parte2_1080p_v2.mp4.parte_* > Letteratura_Lez8_Parte2_1080p_v2.mp4`. Codificato il 28/12/2026 (ora italiana, sera). La Parte 1 non è stata toccata né riconsegnata.

Misure del file nuovo: 1920×1080, 30 fps, x264 veryfast CRF 19, 62480 fotogrammi (= 2082,71 s × 30), durata identica alla pagina (2082,71 s), 148 MB, audio AAC 48 kHz copiato senza ricodificare dal file Vimeo (stesso audio, stessi −16,8 LUFS, picco −3,0 dBTP).

## Correzioni 28/12

### BLOCCANTE · P2 15:11–23:51 · pagine antologiche T6 e T7 come immagine intera, testo illeggibile → **FATTO**
- Partenza: video 1080p scaricato da Vimeo (id 1252935029), non esiste il ramo revisione. Ho sostituito **solo la zona della card** (e il numero «Pagina N» in basso a destra) nelle due finestre 15:08,5–18:29,0 (T6) e 20:45,5–24:15,0 (T7), tagli esatti al fotogramma. Fuori da queste finestre il video è identico, riquadro del docente e audio compresi.
- Le parole del docente non sono toccate (audio copiato, nessun taglio). Il cambio schermata segue la sua lettura: ho trascritto l'audio della Parte (trascrivi.py, Parakeet) e ogni schermata parte quando comincia a leggere i versi che mostra (tolleranza ±0,5 s; verificato a vista con fotogrammi in 30 punti).
- Cosa si vede ora: i versi che il docente **legge ad alta voce**, ingranditi dalle pagine del suo file (`Letteratura_Lez8_videodispensa.pptx`, release `mazzotti-letteratura-V`), 5–8 versi per schermata, corpo del libro ≈ 37–46 px (scala 0,92–1,10 sull'immagine originale; il testo del libro ha una riga di ≈ 57 px a scala 1,0). 28 schermate: T6 = 8 (introduzione + vv. 1–7, 8–14, 15–21, 22–31, 32–38, 39–45, 46–51), T7 = 20 (introduzione + vv. 1–128 a gruppi). Dissolvenza di 0,2 s tra una schermata e l'altra, card gialla come nel modello, fondo bianco.
- Le due schede introduttive («La sera fiesolana», «La pioggia nel pineto»: data, metro, temi principali) sono rifatte come **testo vero in Figtree 32 px**, con le parole del libro (stampato «(1904)» per le Laudi, il docente dice «1903»: lasciato come sul libro).
- Tolti dalla vista: il QR «audiolettura», la parafrasi e le note a fondo pagina, le domande di comprensione. Sono piccolissimi e il docente **non li legge**. Per lo stesso motivo non c'è più la pagina 37 (solo note), che compariva da 16:46 a 17:02 mentre il docente stava ancora leggendo i vv. 18–21: ora resta la schermata dei vv. 15–21 fino a 16:58.
- Numero di pagina in basso a destra: quello della pagina del libro da cui vengono i versi (34, 35, 36, 38, 39, 40 e 41, 42, 43, 44, 45, 47–52). **La dispensa A4 e il PDF delle mappe non sono stati rifatti** (non richiesto): la master deve rigenerare la dispensa perché resti identica al video (le slide T6/T7 vecchie hanno le pagine piccole).
- Limiti: le immagini del libro nel file del docente sono a risoluzione limitata (≈ 2000 px di larghezza, già ingrandite dall'editore): ingrandite a 1,0–1,1 restano leggibili ma un po' morbide. Se serve testo vettoriale nitido basta ribatterlo (non l'ho fatto per non cambiare i versi senza controllo della master).

### Verifiche
- `controllo_rapido.py` sul file nuovo: **ESITO OK** (ERRORI vuoto; pause mute oltre 2,5 s: nessuna; nome del docente nel piè di pagina: nessuno; schede con fasce: nessuna; schermate ferme oltre 3 min: nessuna). Foglio dei fotogrammi guardato: vedi `foglio_fotogrammi_*.jpg`. Lo stesso foglio mostra invece (non toccati) mappe «1 DI 3» ecc., sigla e schede come prima.
- Controllo a vista con fotogrammi ai bordi delle finestre (908,3/908,6; 1108,9/1109,1; 1454,9/1455,1) e a 30 istanti dentro: nessun lampo, titolo e docente invariati.
- Durata, fotogrammi e peso misurati con ffprobe.

### NON fatto / NON verificato
- Un agente separato di controllo leggero **non è stato fatto** (la mia sola verifica è quella sopra).
- Timbro, sincronia labiale, tagli del docente: non rimisurati, perché audio e riquadro del docente sono quelli del file Vimeo (non toccati); il file Vimeo è già una ricodifica di Vimeo: il video sotto le card è quindi una seconda codifica da quel sorgente (non avevo l'originale di montaggio).
- Non rifatti i `.vtt` (tempi invariati) né le `soste`: i tempi dei quiz non cambiano (durata e fotogrammi uguali), quindi **nessun `soste_*.json`**.
- MIGLIORIE non toccate (non bloccanti): mappa 1/3–3/3 e titolo, lampo chiaro 34:17, compiti non letti nel video finale (`compiti.json` allegato, copiato da `CT.ap` della pagina: 4 compiti, serve la voce COMPITI per metterli nel video), nessun approfondimento in P1 ecc.
- Il `timeline_Parte2_v2.json` e la `scheda_pubblicazione_Parte2_v2.json` sono ricostruiti dai dati della pagina (tappe e soste di `CFG`, quiz di `QZ`) perché non esisteva la timeline originale; la durata è misurata sul file nuovo.

### Fonti
Tutto il materiale è del docente (pptx della release `mazzotti-letteratura-V`). Nessuna immagine esterna. Strumenti usati: cartella `strumenti/`.


---

## Compiti 29/12 (file v3: `Letteratura_Lez8_Parte2_1080p_v3.mp4`)

Difetto BLOCCANTE (controllo finale, P2 34:37): **compiti non nel video** → **FATTO**. Il v3 sostituisce il v2 (a pezzi da 90 MB `.parte_00`, `.parte_01`; sha256 dell'intero file in `.sha256`, dei pezzi in `.pezzi.sha256`; ricomporre con `cat Letteratura_Lez8_Parte2_1080p_v3.mp4.parte_* > Letteratura_Lez8_Parte2_1080p_v3.mp4`). Il v2 è stato ricomposto e verificato con sha256 prima di partire.

- **Copiato senza ricodifica** il video del v2 da 0 a 34:17,03 (2057,033 s, 61711 fotogrammi, ultimo fotogramma prima della scheda «Fine della lezione»); audio copiato fino a 34:18,22 (2058,219 s), in un silenzio di 1 s: la giunzione cade nel silenzio, senza click.
- **Ricodificata solo la coda** (x264 veryfast CRF 19, AAC 192k 48 kHz, 1080p 30 fps, stesso formato del resto): scheda «Fine della lezione» → **sigla finale del kit con avviso diritti** (`Sigla_finale_5s_con_avviso_diritti.mp4`, 5 s) → dissolvenza 0,3 s → **intro «Compiti»** (blu scuro a tutto schermo, Figtree/Bricolage, logo, jingle `titolo.wav`, circa 3,3 s) → **i 4 compiti del docente** (testo esatto di `compiti.json`), uno alla volta in card con bordo e pallino gialli (testo 46 px), `trans.wav` e dissolvenza 0,3 s a ogni cambio → scheda finale con la riga «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti» → dissolvenza a nero di 0,5 s.
- **Nel v2 la sigla finale era senza l'avviso dei diritti**: nel v3 è quella del kit, con l'avviso in basso al centro, bianco. Tolta anche la vecchia scheda «Compiti» bianca muta.
- **Voce Kore** `COMPITI` (voci-letteratura-V-lez08, `vox/COMPITI.wav`, 67,57 s, r 1,00 dalla master, bordo 50 ms = 0,0): una sola voce, frase per frase («Compiti. Leggi con calma ogni consegna.» / Primo… Quarto… / riga finale). Guadagno +1 dB con limitatore (−1,5 dBFS), dissolvenza 30 ms ai bordi. Tempi delle card presi dalle pause della voce (card visibile 0,35 s prima della frase). Nessun nome del docente.
- Durata v3: 2138,57 s = 64157 fotogrammi (×30), 150 MB. Coda: nessuna pausa muta oltre 2,5 s (la più lunga è circa 1,6 s, tra le frasi della voce; l'ultima, a fine file, 0,8 s).
- File aggiornati: `timeline_Parte2_v3.json` (aggiunte sigla finale e compiti), `scheda_pubblicazione_Parte2_v3.json` (durata), `compiti_v3.json` (stessi 4 compiti del docente, invariati), controllo rapido e foglio fotogrammi sul v3.

### Compiti 29/12 · NON fatto / NON verificato
- Un agente separato di controllo **non** ha controllato questo v3: i controlli sono miei (controllo rapido + foglio fotogrammi guardato + silenzi).
- La voce COMPITI non è stata riascoltata da me: mi affido alla trascrizione della master (r 1,00). I tempi delle card sono presi dalle pause della voce, non da una trascrizione parola per parola mia.
- Giunzione audio coda/testa: riga AAC ricodificata dopo il silenzio, con possibile scarto di sincronia al massimo ~45 ms (priming AAC) solo nella parte finale, che non ha il docente.
- Il resto del video è identico bit per bit al v2 (nessun'altra correzione). `.vtt` e dispensa non rifatti: i sottotitoli dei compiti (circa 70 s) vanno aggiunti sul finale se la master li vuole; per Parte 2 non c'era un `.vtt` nel v2.
- Pagina e soste: le soste (VF a 2052 s) non cambiano; la durata del video è cambiata (2082,71 → 2138,57 s): la master deve aggiornare la durata nella pagina.

### Compiti 29/12 · controllo rapido sul v3
`controllo_rapido.py` sul v3: **ESITO OK**. ERRORI vuoto; −16,8 LUFS, picco −1,3 dBTP; 1920×1080 30 fps, 35,64 min, 150 MB; pause mute oltre 2,5 s: nessuna; nome del docente nel piè di pagina: nessuno; schede con fasce: nessuna; schermate ferme oltre 3 min: nessuna; titolo in copertina 2/2 parole. Foglio fotogrammi (`foglio_fotogrammi_…_v3.jpg`) guardato: l'ultimo fotogramma è la card del compito (blu scuro, bordo giallo). Sigla finale e schede dei compiti verificate a vista su un foglio a parte dei fotogrammi della coda (2054–2138 s).
