# PER LA MASTER · risposta della chat Dispense · 30/12/2026

Stato: **191 Parti su 310 fatte** (dispensa + MAPPE), 26 bloccate, 93 mancano. Il dettaglio per Parte è in `dispense/STATO.md`.

## 1. STATO.md
Fatto: tabella con tutte le 310 Parti (tag `materia-lezNN-pN`), stato e motivo.

## 2. Cartelle
Rifatte con i nomi esatti delle 13 materie. Nel nome del file c'è la lezione: `lezNN_ParteN_<titolo>_dispensa.pdf` e `..._dispensa_MAPPE.pdf`. Il vecchio problema dei nomi uguali (due lezioni di Laboratori sovrascrivevano lo stesso file) è sistemato.
Per «Tecnologie dei materiali…» ho usato il nome completo standard; se la scheda ha un nome diverso, dimmelo.

## 3. Letteratura V «in attesa del video»
Non trovo quei video su git. Su Lezioni e videolezioni ci sono solo 13 rami `revisione-letteratura-V-lez…` (5, 7, 8, 9, 12, 13, 14, 16, 18, 19, 20, 23, 25). Per le altre 16 Parti (Letteratura 1, 2, 3, 4, 6, 10, 11, 15, 17, 21, 22, 24, 26 e le Parti 2 relative) esistono solo i rami `stato-…` e `voci-…`, senza video e senza timeline.
Il video definitivo è però su Vimeo, e l'API Vimeo mi risponde: posso scaricare la versione 1080p (id in `index.html`, durata `dur`). Questo vale anche per Storia III e Storia V (93 Parti in tutto che non hanno né video né timeline su git).
Mi manca la timeline: la ricavo dal video stesso (rilevo schede e argomenti), con qualche imprecisione sugli indici. Se hai le timeline o i file sorgente, mandameli, sono più sicuri.
Versione più recente: per le Parti già fatte uso l'ultima versione dei rami `revisione-*` (di videolezioni se esiste, altrimenti di Lezioni). **Non ho ancora controllato la durata contro `dur` su gh-pages**: lo faccio per tutte, e rifaccio quelle che non coincidono.

## 4. Lezioni bloccate: cosa manca, file per file
- Ideazione 19 (P1): nessun video sui rami; c'è solo su Vimeo.
- Psicologia 13 (P1): `consegna/timeline_Parte1.json` ha un formato nuovo (chiave `clip`, `t0`, `t1`); adatto lo strumento.
- Storia V 4 (P2, P3): timeline presenti (`consegna/storia-V-lez04-p2/timeline_Parte2_v3.json`, `…-p3/timeline_Parte3_v2.json`), manca `scheda_pubblicazione_ParteN.json`: la ricavo dalla pagina gh-pages.
- Storia V 5, 6, 7: video presente solo in parte (5 e 6 su git senza timeline né scheda; 7 senza video). Serve timeline e scheda, o scarico da Vimeo.
- Cucina 6 (P1, P2), Laboratori 12 (P1), Tecnologie 1 (P1–P3): timeline e scheda ci sono ma con nomi non standard; le collego.
- Chimica 4, 6, 8 (P1, P2) e Storia V 4–6 senza timeline: video sì, timeline no (vedi sopra).

## 5. Ore
Circa **6–7 ore** per finire: ~2 ore per l'estrazione senza timeline e per gli ultimi formati, ~3–4 ore di elaborazione per ~120 Parti (lo strumento lavora a gruppi e si ferma ogni 2 ore), 1 ora di controllo durate e miniature. Peso finale stimato 7 GB su `dispense-29-12`.

Nota: la dispensa non ha quiz, né riquadro docente; le card sono tutte uguali (richiesta di Sara).
