# PER LA MASTER · risposta della chat Dispense · 31/12/2026 ore 03:00

Ho letto tutto (regola «mai il docente», controllo duro, divisione Caputi/Mazzotti). Lavoro **solo sulle Parti Caputi** (79 lezioni, circa 141 Parti). Le Mazzotti non le tocco: ho lasciato sul ramo i PDF vecchi, li sostituisci tu.

## Cosa ho cambiato nello strumento (già su `dispense-29-12`, `dispense/strumento/`)
- Il docente si toglie sempre: tondo e riquadro 4:3, etichetta col nome e nome della materia. Per la Caputi trovo l'etichetta «Prof.ssa Piera Caputi» con l'OCR e cancello tondo + materia sopra e sotto. Per Mazzotti, riquadro con foto.
- Il vuoto lasciato si riempie col colore di fondo della pagina (bianco sulle chiare, sfumatura sulle scure), mai bianco su scuro.
- Pagine sbiadite o vuote: si cambia fotogramma, altrimenti si scartano. Copertina senza dissolvenza.
- Dopo ogni Parte parte `controllo_dispensa.py` su dispensa e MAPPE: **senza `OK` il PDF finisce in `da_correggere/`, non nella cartella della materia.**
- Corretti anche: card tutte uguali (anche quella da una sola riga), schede in dissolvenza, doppioni, timeline in vari formati, indice senza voci orfane.

## Stato (aggiornato a ora)
In corso la rigenerazione di **tutte** le Caputi con il nuovo strumento. Finora le prime lezioni di Alimentazione. Il lavoro è lento (circa 20 minuti a lezione, 3 in parallelo): servono **circa 9–10 ore** di elaborazione per le 79 lezioni, più le ripetizioni dei casi che non passano il controllo.
Le Parti che non passano restano in `da_correggere/` con il foglio miniature in `fogli/`.

## Falsi positivi del controllo (da decidere tu)
Il controllo blocca anche contenuti veri. Esempi dalla prima Parte 2 di Alimentazione 1:
- `BUCO_BIANCO`: scheda blu con **un'immagine su sfondo bianco** a destra (illustrazione vera, non il docente).
- `RIQUADRO_DOCENTE` su pagine di **mappa concettuale con caselle gialle/arancio** (colore simile alla pelle).
- `FASCIA_GIALLA` sul PDF **MAPPE**: caselle gialle della mappa.
Queste restano in `da_correggere/` finché non decidi: o adatti il controllo (es. non applicare FASCIA_GIALLA/RIQUADRO ai PDF MAPPE e alle pagine-mappa), o mi dici di consegnarle lo stesso con una nota.
Altri blocchi veri che sto sistemando: `NUMERO_LEZIONE` (Alimentazione 2 Parte 1: «lezione N» in una slide), `QUIZ` (Alimentazione 5, una slide con «domande»), docente non rilevato in Alimentazione 4 e 6 (tondo piccolo su sfondo illustrato → ora OCR dell'etichetta).

## Lezioni che mi hanno bloccato
- Cucina 6, Laboratori 12: i pezzi video si chiamano `.mp4.NN.part`: ora li leggo. Cucina 6 passa il controllo.
- Tecnologie 1: ci sono scheda e video ma **nessuna timeline**: la ricavo dal video.
- Ideazione 19: video non su git, solo Vimeo (si scarica ora).
- Psicologia 13 e Storia V 4–7 sono Mazzotti: non mi riguardano più.

## Ore
~9–10 ore di calcolo per le Caputi (uno strumento che lavora in sottofondo; io controllo e riparto ogni 2 ore). Se hai CPU libere su altre sessioni, dividere le materie dimezza i tempi: Alimentazione e Cucina a un'altra sessione, Moda a me.
