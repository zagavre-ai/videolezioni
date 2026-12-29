# Controllo sincronia card / voce della prof (14 punti) — Lez. 5 Scienza e cultura dell'alimentazione

Controllore indipendente. Nessuna correzione fatta.
Scarto = minuto in cui il bordo giallo passa alla card **meno** minuto in cui la prof comincia la frase (negativo = card in anticipo, positivo = card in ritardo).

| # | Parte | Pezzo | Minuto video (cambio card) | Testo card (prime 8 parole) | Minuto prof (inizio frase, dal .vtt) | Scarto s | Entro ±1 s |
|---|---|---|---|---|---|---|---|
| 1 | 1 | D1 | 5:40.0 (340,0) | Oltre ai muscoli, la carne è composta anche | 5:24.7 «Dopo i muscoli abbiamo il nostro tessuto connettivo» | +15,3 | no (fuori ±3) |
| 2 | 1 | D1 (2ª) | 12:17.3 (737,3) | Dopo la morte, la carne subisce trasformazioni chimiche | 12:17.6 «Infatti, dopo la morte dell'animale» | −0,3 | sì |
| 3 | 1 | D2 | 19:41.4 (1181,4) | La classificazione commerciale europea SEUROP, viene utilizzata | 19:49.9 «Passiamo adesso alla classificazione commerciale europea SEUROP» | −8,5 | no (fuori ±3) |
| 4 | 1 | D2 (2ª) | 24:39.6 (1479,6) | Oltre ai bovini già trattati, la categoria | 24:54.9 «Ritornando sulla sezione di classificazione degli animali… parlare degli ovini» (gli ovini sono nominati a 25:05) | −15,3 | no (fuori ±3) |
| 5 | 1 | D3 | 34:33.1 (2073,1) | congelamento: utile alla conservazione a lungo termine | 34:20.8 «L'altro metodo molto utilizzato è il congelamento» | +12,4 | no (fuori ±3) |
| 6 | 1 | D3 (2ª) | 41:52.9 (2512,9) | All'involucro viene solitamente applicato un sigillo in piombo | 41:53.2 «Una volta… viene poi applicato un sigillo in piombo» | −0,3 | sì |
| 7 | 1 | D3 (3ª) | 47:46.9 (2866,9) | Secondo lo IARC (Agenzia Internazionale per la Ricerca sul Cancro) | 47:53.2 «Un esempio può essere l'Agenzia internazionale… IARC» | −6,3 | no (fuori ±3) |
| 8 | 2 | D4 | 3:44.4 (224,4) | Nonostante queste proprietà positive, il consumo di carne | 3:44.6 «In ogni caso, quando noi parliamo di carne, anche se ci sono… positive» (il colesterolo citato nella card arriva a 4:07, nella stessa card) | −0,2 | sì |
| 9 | 2 | D4 (2ª) | 8:23.4 (503,4) | Il consumo di risorse idriche è altrettanto elevato | 8:21.8 «Inoltre gli allevamenti richiedono delle risorse idriche molto elevate» | +1,6 | no (entro ±3) |
| 10 | 2 | D5 | 15:59.3 (959,3) | La freschezza è un parametro di sicurezza essenziale | 15:59.6 «Come riusciamo a capire se il pesce è fresco o meno?» | −0,3 | sì |
| 11 | 2 | D5 (2ª) | 19:53.4 (1193,4) | La loro classificazione può avvenire secondo diversi criteri | 19:53.7 «La classificazione a seconda diversi criteri» | −0,3 | sì |
| 12 | 2 | D6 | 28:15.0 (1695,0) | Durante il trasporto verso casa è bene utilizzare | 28:31.9 «La situazione importante nel momento in cui… acquistare… il trasporto» (1720,6 «I prodotti ittici e il trasporto») | −16,9 | no (fuori ±3) |
| 13 | 2 | D6 (2ª) | 34:11.0 (2051,0) | gasteropodi: capo differenziato con tentacoli e una larga suola | 34:17.1 «Poi abbiamo i gasseropodi» | −6,1 | no (fuori ±3) |
| 14 | 2 | D6 (2ª) | 35:24.1 (2124,1) | brachiuri: addome breve e ripiegato sotto il torace | 35:26.5 «e dall'altra parte abbiamo i brachiori» | −2,4 | no (entro ±3) |

## Riassunto
- **Entro ±1 s: 5 su 14** (punti 2, 6, 8, 10, 11).
- **Tra ±1 e ±3 s: 2 su 14** (punti 9, 14). Quindi entro ±3 s: 7 su 14.
- **Fuori ±3 s: 7 su 14** (punti 1, 3, 4, 5, 7, 12, 13), con scarti da −16,9 s a +15,3 s, in entrambe le direzioni (card in anticipo in 5 casi, in ritardo in 2).
- Parte 1: 2/7 entro ±1 s, 5/7 fuori ±3 s. Parte 2: 3/7 entro ±1 s, 2/7 tra 1 e 3 s, 2/7 fuori ±3 s.
- **Esito: la sincronia NON è a posto.** Metà dei punti sbaglia di oltre 3 s, spesso di 6–17 s. Nessuna card è risultata «non pronunciata»: la prof dice sempre la frase, ma spesso in un altro momento.

## Come ho misurato
- Pezzi D* ricavati da timeline_Parte1/2.json; per ogni pezzo ho cercato i cambi di card con la differenza tra fotogrammi (1 fps su tutto il pezzo) nella zona sinistra della slide. Poi ho affinato a 8 fotogrammi/s (precisione ≈ ±0,15 s) e guardato i fotogrammi per leggere la card con il bordo giallo.
- Punti scelti tra i cambi trovati, almeno 30 s dopo l'inizio del pezzo (punto 10 e 11, 13: 34–31 s). Parte 1: sette pezzi D diversi (D1, D1b, D2, D2b, D3, D3b, D3c). Parte 2 ha solo sei pezzi D: sei punti in pezzi diversi più un secondo punto (n. 14) nell'ultimo pezzo.
- Minuto della prof: dalle cue del .vtt (inizio della cue che contiene l'inizio della frase della card).

## Cosa non ho potuto verificare / limiti
- Il .vtt è una trascrizione automatica, con errori (es. «gasseropodi», «brachiori», «SEROP») e cue spezzate: l'inizio frase può sbagliare di 1–2 s. Non ho riascoltato l'audio.
- I punti 1, 3, 4, 5, 7, 12, 13 hanno scarti molto più grandi dell'incertezza del .vtt: il risultato «fuori» non dipende da questo.
- Punto 8: la card comincia con «Nonostante queste proprietà positive…» (prof a 3:44,6) ma contiene anche il colesterolo, detto a 4:07: ho preso l'inizio della frase.
- Punto 4: la card «Oltre ai bovini già trattati… ovini» compare mentre la prof parla ancora dei tagli di terza categoria (fino a 24:54).
- Ho controllato 14 cambi su molte decine di card per Parte; non so se gli altri siano in sincrono. Non ho controllato la card sbagliata che resta accesa dopo un cambio, né i cambi di card nella stessa slide con differenze di pixel piccole.
- Parole delle card, tagli, volume, immagini e tutto il resto del §11: non controllati.
