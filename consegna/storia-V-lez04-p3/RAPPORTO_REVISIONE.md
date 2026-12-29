# Storia V · La Prima guerra mondiale · Parte 3 · v2

## Correzioni 28/12 · SP3_3
Il ripasso a inizio P3 (argomento «La guerra totale») dava per già visti guerra navale e armeni, che il docente dice solo in P3. Decisione della master (29/12). Voce nuova SP3_3.wav (24,6 s, generata dalla master) montata al posto della vecchia (43,4 s).

- **Voce:** dal 94,71 al 119,32 s. Dissolvenza 30 ms dentro e fuori, bordi 0,000 e 0,001 (soglia 0,03). Livello −13,7 LUFS nella finestra, come la voce vecchia (−13,5), picco di tutto il video −1,5 dBTP. Tagli solo nel silenzio (94,6 e 138,17 della vecchia traccia). Il parlato del docente non è stato toccato.
- **Card del ripasso:** restano 3 (mobilitazione economica, fronte interno, donne), accese sulle frasi: 97,2, 101,6 e 109,3 s. Le card 4 «guerra sui mari» e 5 «genocidio degli armeni» non ci sono più. La scheda resta ferma 8 s sulla card 3, poi dissolvenza di 0,4 s sulla copertina mentre parte il benvenuto. Silenzio massimo 1,5 s.
- **Durata:** P3 passa da 3028,33 a 3009,53 s (−18,8 s, cioè 564 fotogrammi). Ricodificati 872 fotogrammi (circa 29 s) attorno alla scena. Il resto del video è copiato senza ricodifica. L'audio è ricodificato in AAC 192k 48 kHz. Sincronia video/audio mantenuta (scarto 0,02 s, già presente nell'originale).
- **Soste P3** (`soste_storia-V-lez04-p3.json`, tutte −18,8 s): Q7 1023,57; Q8 1695,87; Q9 2221,37; Q10 2422,17; Q11 2865,73; VF 2919,93. Verificate con fotogramma: scheda quiz o VF visibile a t−1,3 e assente a t−1,9.

## Controllo rapido
ESITO OK. 50,16 min, 1920×1080 30 fps, 332 MB, LUFS −16,8, picco −1,5, nessuna pausa muta, nessun nome nel piè di pagina, nessuna scheda con fasce.

## File
Video `_v2` in 4 pezzi da 90 MB con `SHA256.txt` (anche dell'unito); `soste_storia-V-lez04-p3.json`; `timeline_Parte3_v2.json` e `Storia_V_Lez4_Parte3_1080p_v2.vtt` (ricavati dalla pagina con i tempi scalati e i sottotitoli del ripasso rifatti sulla nuova voce); `compiti.json`; foglio fotogrammi e json del controllo.

## Non verificato / non fatto
- La barra sottile di avanzamento in basso nella scheda del ripasso salta di qualche secondo nei punti di taglio e resta ferma durante la sosta finale (non c'è il sorgente della scena).
- `timeline`/`scheda_pubblicazione` non rigenerate con `scheda_da_timeline.py`. Il `.vtt` non è rifatto sul video finale col riconoscimento del parlato.
- Il ripasso resta su fondo bianco (miglioria già nota, non toccata). P1 e P2 non toccate qui; P2 v2 è già in pagina.
