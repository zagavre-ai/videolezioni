# Ideazione 12 · Il '400 italiano · Correzioni 29/12 (Parti 1 e 2, `_v3`)

**Difetto:** nell'ultima domanda di ogni quiz e della verifica, per circa 0,3 s nella dissolvenza verso il nero si vedeva la risposta giusta evidenziata e «✓ Risposta corretta: X».

## Cosa ho fatto
- Ho cercato il difetto su **tutti** i fotogrammi della v2, non solo sui due minuti segnalati. È presente in 6 punti, sempre alla fine dell'ultima domanda: P1 18:14,6 (Q1), 36:19,4 (Q2), 50:07,5 (Q3); P2 14:45,8 (Q4), 30:51,8 (Q5), 37:51,2 (verifica).
- In ogni punto ho rifatto 8 o 9 fotogrammi: la scheda neutra (la domanda senza risposta, presa dal fotogramma subito prima) con la stessa dissolvenza verso il nero, misurata fotogramma per fotogramma. Il resto del video e l'audio sono copiati senza ricodificare. Ricodificati solo 3 gruppi di fotogrammi per Parte (x264 veryfast CRF 19).
- Fotogrammi: P1 90230, P2 70840, come prima (durata × 30). Durata P1 3007,75 s; P2 2361,35 s (prima 2361,39: la scheda dei compiti non cambia, la differenza è 0,03 s sulle marche di tempo del contenitore). Le soste dei quiz cadono prima dei punti toccati, quindi `soste_*.json` non cambia.

## Controlli arrivati in fondo
- Rilevamento automatico sui fotogrammi della v3: nessuna risposta visibile in nessun quiz né nella verifica (l'unico segnale, a P2 1958,2 s, è il riepilogo delle mappe, identico alla v2).
- Ho guardato i 6 punti a luminosità ×3 (per vedere anche i fotogrammi quasi neri): nessuna evidenziazione, nessuna riga «Risposta corretta».
- La sigla con l'avviso dei diritti, dopo la verifica di P2, è intatta.
- `controllo_rapido.py`: **ESITO OK** su P1 e P2 (−16,3 LUFS, nessuna pausa muta, nessun nome nel piè di pagina). Ho guardato il foglio dei fotogrammi di P2.

## Non verificato
- Non ho riascoltato l'audio: è la stessa traccia AAC della v2, copiata byte per byte.
- Il foglio dei fotogrammi di P1 non l'ho aperto.
- L'agente separato leggero del §11 non l'ho eseguito.
- Le migliorie (ripasso a 16:30 sul piè di pagina, Dispensa pag. 59) non sono state toccate.

## File
Video `_v3` a pezzi da 90 MB (`.part00`, `.part01`), `SHA256.txt` (pezzi e file interi), `timeline_ParteN_v3.json`, `scheda_pubblicazione_ParteN_v3.json`, foglio e json del controllo rapido.
