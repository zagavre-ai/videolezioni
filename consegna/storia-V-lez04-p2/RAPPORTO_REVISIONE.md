# Storia V · La Prima guerra mondiale · Parte 2 · v3

## Correzioni 29/12
**Punto (bloccante):** P2 2:42–5:00, il docente parla ancora dell'argomento 3 (minoranze pacifiste, socialisti) ma sullo schermo c'era la slide dei fronti senza card accesa.

**Verifica con la trascrizione** (ricavata dal vtt della v2 e da `t2.json`/`.srt`): 162,3 «Andiamo avanti, i fronti di guerra» · 167,8–264,5 minoranze pacifiste e socialisti (fino a «…che il mio popolo sta attaccando») · 265,5 «Bene, quindi capite che si prefigurano due fronti, quello occidentale…» · 283,5 fronte orientale · 295,6 Serbia.

**Nel materiale del docente (`SLIDE/LEZIONE 4.pdf`, 24 pagine, release `mazzotti-storia-V`) NON esiste nessuna slide né card sulle minoranze pacifiste**: il parlato non è sul suo testo. Le card nuove sono perciò **frasi intere dette dal docente** (testo preso dalla trascrizione automatica, solo accenti/maiuscole/«allinearsi» sistemati), nella grafica del modello. Il testo è da ricontrollare ascoltando (la trascrizione automatica è grezza); le parole dette non sono cambiate, l'audio è copiato com'è.

**Cosa è stato fatto.** Solo il video di 167,4–295,7 s (immagine; audio, durata e fotogrammi identici: 69431 fotogrammi, 2314,37 s). Ricodificati 132,1 s (3964 fotogrammi, x264 veryfast CRF 19), il resto del video copiato senza ricodifica; audio copiato dal v2. Riquadro del docente e fascia gialla non toccati. Dissolvenze di 0,3 s solo sul video, nei silenzi del docente.

| Minuto | Parlato | Card accesa PRIMA (v2) | Card accesa DOPO (v3) |
|---|---|---|---|
| 2:42–2:47 | «Andiamo avanti, i fronti di guerra» | nessuna (slide fronti) | nessuna (slide fronti, come prima: il docente la annuncia) |
| 2:47,4–3:04 (167,8) | minoranze pacifiste, fratellanza internazionale | nessuna | slide «Le minoranze pacifiste» card 1 (parole chiave: Minoranze pacifiste) |
| 3:04–3:25 (184,5) | capitalisti, borghesi mandano in guerra i figli dei contadini | nessuna | card 2 (Fratellanza internazionale) |
| 3:25–3:34 (205,1) | i socialisti prendono posizione contro la guerra | nessuna | nuova schermata, card 1 (Partiti socialisti) |
| 3:34–3:43 (214,4) | travolte dal sentimento interventista | nessuna | card 2 (Sentimento interventista) |
| 3:43–4:04 (223,0) | socialisti francesi: la patria è in pericolo | nessuna | nuova schermata, card 1 (Patria in pericolo) |
| 4:04–4:25 (244,7) | «Quando la nazione è attaccata… l'ideologia viene meno» | nessuna | card 2 |
| 4:25–4:43 (265,5) | due fronti, occidentale, franco-tedesco | nessuna | slide fronti, card 2 «guerra di posizione… fronte occidentale» (parola chiave Guerra di posizione) |
| 4:43–4:55 (283,5) | fronte orientale, Russia | nessuna | stessa card 2, parola chiave «Fronte orientale» |
| 4:55–5:00 (295,6) | Serbia, fronte | card 2 (si accendeva qui) | card 2 (identica alla v2, la dissolvenza torna al video originale) |
| da 4:58 | pianificazioni, piano Schlieffen | card 1 | card 1 (invariato) |

Schermata nuova max 3 card (di fatto 2), testo 40,4 px come il modello, bordo giallo all'inizio della frase (±0,6 s), ogni schermata dura 9–42 s (nessuna oltre 3 minuti). Intestazione delle slide pacifiste: «03 · 1914: il casus belli e la reazione a catena» (è l'ultimo punto dell'argomento 3 detto dopo il titolo dell'argomento 4: la master può decidere di spostare il pezzo in P1; non fatto).

## Invariati (verificato)
Soste: Q4 794,33, Q5 1716,67, Q6 2269,57 (`soste_storia-V-lez04-p2.json`, uguale al v2). Durata 2314,37 s. Quiz Q6 invariato (`quiz_Q6_P2.json`). Fotogrammi controllati dopo la ricodifica: 24 punti tra 165 e 298 s sul fotogramma 1080p (nessun testo tagliato, nessuna sovrapposizione col riquadro). Fuori dal tratto toccato i fotogrammi sono identici al v2 (confronto a 100, 1000, 2000, 2300 s: differenza 0,0).

## Controllo rapido P2 v3
LUFS −16,5; picco −1,3 dBTP; 1920×1080 30 fps; 256 MB; nessun nome nel piè di pagina; nessuna scheda con fasce; nessuna schermata uguale oltre 3 minuti; titolo copertina 3/3 parole. ESITO «DA CORREGGERE» **solo** per la pausa muta 38:12 (3,4 s, glossario), già nota dal v2, non bloccante, non toccata (accorciarla sposterebbe le soste). Per il punto corretto nessun errore.

## Non verificato / non fatto
- Sincrono labbra, timbro, voce: invariati (audio e webcam non toccati), non rimisurati.
- `scheda_pubblicazione_Parte2` non rigenerata (mancano le scene originali, come nel v2); `timeline_Parte2_v3.json` e `.vtt` sono quelli del v2 (tempi invariati).
- «Ehm. Allora.» a 165,2 s resta (miglioria del controllo).
- Le card nuove usano la trascrizione automatica (es. «questioni pacifiste»): da ascoltare per conferma.
