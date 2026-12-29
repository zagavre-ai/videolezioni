# Rapporto · Letteratura V · Giovanni Verga · Parte 1 (letteratura-V-lez05) · v3

## Compiti 29/12
- **Difetto:** nel video c'era solo la scheda «Compiti» muta (59:13); i compiti del docente non si vedevano né si sentivano.
- **Fatto:** partito dal v2 consegnato (sha256 verificato contro il `.sha256` del ramo `revisione-letteratura-V-lez05` di Lezioni: identico). Tutto il video fino a 3546,667 s (59:06,7, inizio della sigla finale) è **copiato senza ricodifica**: 106 400 fotogrammi, audio identico. Dopo la giunzione (sul fotogramma chiave, stessi parametri) è ricodificata solo la coda (x264 veryfast CRF 19, AAC 192k 48 kHz, 1920×1080 30 fps):
  1. **sigla finale con l'avviso dei diritti**: era già presente nel v2 (kit, 5 s, «Grazie per l'attenzione» + avviso in basso); è stata mantenuta tale e quale. Non è stata aggiunta una seconda sigla. La correzione al controllo A (che la dava assente) non era dunque necessaria;
  2. **intro «Compiti»** di 3,5 s, blu scuro a tutto schermo, Bricolage/Figtree, logo, con jingle `titolo.wav` e la voce «Compiti. Leggi con calma ogni consegna.»; dissolvenza di 0,3 s dalla sigla;
  3. **i 4 compiti del docente**, testo esatto di `compiti.json` (parole del docente, con «» e […] come nella pagina), uno alla volta in una card con bordo e pallino gialli (testo 52 px, etichetta «Compito N di 4» a 40 px), `trans.wav` e dissolvenza di 0,3 s a ogni cambio. Ogni card appare 0,35 s prima del «Primo/Secondo/Terzo/Quarto» della voce; i tempi sono presi dalla trascrizione della voce;
  4. **voce Kore `COMPITI`** (ramo `voci-letteratura-V-lez05`, 65,49 s, r 1,00) con dissolvenza di 30 ms ai bordi, +2,4 dB e limitatore per il −16 LUFS;
  5. **riga finale** a voce e sullo schermo: «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.», poi dissolvenza a nero di 0,6 s.
- Nessun nome del docente (né voce né schede). Nessuna pausa muta oltre 0,6 s nella coda (silencedetect −50 dB, d ≥ 0,5 s: massima 0,60 s; ultimo secondo = dissolvenza a nero).
- **Durata:** 3559,91 s → **3617,71 s** (+57,8 s); 108 531 fotogrammi = 3617,708 × 30 (106 400 + 2 131). **La pagina va aggiornata dalla master: `CFG.dur` → 3617,7.** Soste invariate (Q1–Q5 e VF a 3541,4 s sono prima della giunzione): nessun `soste_*.json`. `timeline_Parte1_v3.json` identica alla v2 (nessun tempo cambia), `scheda_pubblicazione_Parte1_v3.json` con `durata_s` 3617,71; `compiti_v3.json` = i 4 compiti.

## Misure
- Coda: −16,5 LUFS (ebur128), picco campione −2,6 dBFS (primo giro −0,9 dBTP respinto dal controllo rapido: limitatore abbassato e coda ricodificata solo nell’audio).
- Giunzione: video senza salti (timestamp regolari su tutti i 108 531 fotogrammi), audio contiguo (nessun click: la scheda è nel silenzio/dissolvenza della sigla). Scarto della traccia audio rispetto al v2: 0,7 ms.
- `controllo_rapido.py`: vedi json e foglio fotogrammi in cartella (esito in fondo).

## Non verificato / limiti
- Il controllo dell'agente separato (§11) **non è stato fatto**.
- Voce COMPITI trascritta da me con il riconoscitore locale (testo corretto, comprese le 4 domande e la riga finale); non riascoltata la pronuncia «Mazarò» (la trascrizione la rende «Mazarò», senza accento di ricerca: da riascoltare).
- Bordi voce (ultimi 50 ms) non misurati da me: dissolvenza 30 ms applicata; il json della master dà bordo 0,0.
- Sottotitoli `.vtt`: **non fatti** (nel v2 non esisteva un .vtt su nessun ramo); i cue dei compiti vanno aggiunti se la master rigenera i sottotitoli: tempi voce in coda al video da 3551,3 s (voce parte a 3551,32 s e finisce a 3616,81 s).
- Il resto del video (v2) non è stato riesaminato: le migliorie 28/12 non toccate (schede di ripasso bianche 28:25 e 33:22, mappa compressa 55:37) restano.

## Esito controllo rapido (sul v3 finale)
`controllo_rapido.py` arrivato in fondo: **ESITO OK** — 1920×1080 30/1, 361 MB, −16,4 LUFS, picco −1,4 dBTP, nessuna pausa muta, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 minuti, titolo in copertina 2/2. Il foglio dei fotogrammi si ferma a 59:02 (non mostra la coda): la coda l'ho guardata a parte su 15 fotogrammi (sigla finale, intro Compiti, i 4 compiti, riga finale, dissolvenza a nero) e corrisponde a quanto descritto sopra.
