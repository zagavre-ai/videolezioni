# Letteratura V · lezione 9 · Parte 2 · v3

## Compiti 29/12
Difetto BLOCCANTE (controllo finale, P2 55:44): compiti del docente non nel video, solo la scheda muta «Compiti». **FATTO.** La Parte 1 non è toccata.

- Partenza: `Letteratura_Lez09_Parte2_1080p_v2.mp4` (ricomposto dai pezzi del ramo revisione-letteratura-V-lez09 di Lezioni, sha256 del file intero identico a quello del `.sha256` consegnato: 17378613…33df).
- **Copiato senza ricodifica** il video fino a 3330,2 s (55:30,2, prima della scheda «Verifica finale») e l'audio fino a 3333,0 s (dentro il silenzio della scheda di verifica: giunzione senza click, max differenza tra campioni 0,0005). Ricodificati solo gli ultimi 10 s del vecchio finale (verifica finale, sigla finale del kit con avviso diritti, fino a 3340,0 s) e la coda nuova, con gli stessi parametri (x264 veryfast CRF 19, AAC 192k 48 kHz, 1920×1080 30 fps).
- Tolte le due schede mute «Ora tocca a te» e «Compiti» (3340,2–3348,8 s). Al loro posto, dopo la sigla finale con l'avviso dei diritti (già del kit `Sigla_finale_5s_con_avviso_diritti`, invariata):
  1. **intro «Compiti»** (3,45 s, blu scuro a tutto schermo, Bricolage/Figtree, logo) con jingle `titolo.wav`; la voce dice «Compiti. Leggi con calma ogni consegna.»;
  2. i **4 compiti del docente** (testo esatto di `CT.ap` della pagina p2, uguale a `compiti.json`), uno alla volta in card con bordo e pallino gialli, testo 52 px, con `trans.wav` e dissolvenza di 0,3 s a ogni cambio; la card compare 0,35 s prima della parola «Primo/Secondo/Terzo/Quarto»;
  3. **voce Kore `COMPITI`** (voci-letteratura-V-lez09, vox/COMPITI.wav, 54,45 s, r 1,00, bordi 0,0 secondo la master), con dissolvenza di 30 ms; i tempi delle card sono presi dalla **trascrizione della voce** (sherpa-onnx/Parakeet): Primo 3,3 s, Secondo 14,09, Terzo 25,51, Quarto ~36,22, riga finale 49,16 (tempi della voce);
  4. **chiusura**: scheda «I compiti della lezione» con la riga a voce e sullo schermo «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti», poi 1 s e dissolvenza a nero.
- Nessun nome del docente (né voce né schede). Nessuna pausa muta nella coda nuova.
- Aggiunto un `trans.wav` a basso volume sulla scheda «Verifica finale» (3333,5 s) per spezzare il silenzio di 3 s che c'era prima della sigla.
- Durata 3348,83 → **3396,02 s** (101880 fotogrammi video = 3396,0 × 30). Peso 214 MB. Voce COMPITI normalizzata a −16 LUFS con limitatore; coda da 3340 s: −16,1 LUFS, picco vero −1,8 dBFS.
- **Soste invariate** (Q1 1169,33, Q2 2013,07, Q3 2910,83, Q4 3259,1, VF 3331,97): tutto prima del taglio, copiate senza cambiamenti. La pagina va aggiornata dalla master: durata `3348.83 → 3396.02`.
- `.vtt`: invariato fino alla fine del vecchio testo, più 9 cue nuovi per i compiti (tempi proporzionali dentro ogni compito, approssimati); corretto «gesso notturno» → «gelsomino notturno» in un cue esistente.
- `compiti.json`, `timeline_Parte2_v3.json` (invariata), `scheda_pubblicazione_Parte2_v3.json` (solo `durata_s`).

## Misure
`controllo_rapido.py` sul video finale: arrivato in fondo, ESITO «DA CORREGGERE» solo per 9 pause mute 2,7–4,0 s tutte precedenti alla coda (già nel v2, non bloccanti, non toccate). Coda: nessuna pausa muta; −16,1 LUFS; picco −1,5 dBTP; 1920×1080 30 fps; 214 MB; nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 min, titolo 2/2. Foglio fotogrammi guardato (ultimo fotogramma 55:25 «Fine della lezione»; la coda nuova guardata a parte su 8 fotogrammi: sigla, intro Compiti, compiti 1–4, riga finale, nero).

## Non verificato / limiti
- Non ha fatto il controllo l'agente separato (§11): la master ha previsto un solo controllo leggero a fine gruppo.
- Le pause mute oltre 2,5 s segnalate dal controllo rapido sono tutte **precedenti** (0:26, 3:44, 4:11, 4:41, 19:29, 33:33, 48:31, 48:35, 54:19: già nel v2, non bloccanti, non toccate); quelle del vecchio finale (55:31, 55:40, 55:44) sono sparite.
- Voce COMPITI non riascoltata da me: trascritta e confrontata a occhio (la trascrizione automatica scrive «miriche», «la Siuolo», «Gesumino»: sono errori dell'ASR sui nomi, la voce è quella approvata dalla master). «Quarto.» non è nella trascrizione ma c'è la pausa; tempo ricavato dall'inviluppo audio.
- Attacco dell'audio della coda 21 ms dopo l'originale (priming AAC): irrilevante (nessun docente in sincrono in quella zona).
- Sottotitoli dei compiti: tempi approssimati.
