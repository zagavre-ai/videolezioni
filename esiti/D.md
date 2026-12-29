# Esiti controllo finale 29/12 · chat D
Nota ambiente: tesseract non installabile nel contenitore: controllo_rapido.py gira con OCR spento; piè di pagina e titolo guardati a occhio sui fogli. Volume e pause con ffmpeg.

## Blocco 1 (controllo completo)

### Scienza e cultura dell’alimentazione · Lez. 5 · Origine animale · 2 Parti · ESITO: MIGLIORIE

Fonte: `origin/rev-al05`, cartella `consegna/` (un solo commit, 29/12 11:34, nessun `_vN`). Pagine: `gh-pages` `alb-alimentazione-III-IV-lez05-p1` e `-p2`.

**Verificato**
- **sha256:** tutti i pezzi di entrambe le Parti OK (5 pezzi Parte 1, 4 pezzi Parte 2) e il file intero OK (Parte 1 `3decbace…`, Parte 2 `70b5df08…`). Video 1920×1080, 30 fps.
- **Durata video = CFG.dur:** Parte 1 = 3308,53 s (CFG 3308,53), Parte 2 = 2787,47 s (CFG 2787,47). Vimeo (API): 3309 s e 2787 s, caricati il 29/12 alle 12:17, dopo la consegna delle 11:34. La durata è la stessa. Non ho scaricato il video di Vimeo: non ho confrontato i frame.
- **controllo_rapido.py** con il kit di `/home/user/Lezioni`, rifatto da me sui video uniti: ESITO OK in entrambe le Parti, senza errori. Parte 1: −16,6 LUFS, picco −2,0 dBTP, 377 MB. Parte 2: −16,7 LUFS, picco −3,2 dBTP, 347 MB. Nessuna pausa muta oltre 2,5 s. Nessuna schermata ferma oltre 3 minuti. Nessun nome del docente nel piè di pagina.
  - **Stub dichiarato:** `tesseract` non è installato, quindi ho usato uno stub. Il campo «titolo in copertina» del json dice «0/2 parole» solo per questo. Titolo, piè di pagina e fasce li ho guardati a occhio sul foglio. In copertina c’è «Origine animale», uguale al `<title>` della pagina.
- **Fogli dei fotogrammi** (i miei, 24 per Parte) guardati. Fondo bianco. Schede di titolo, quiz, ripasso e glossario in blu scuro a tutto schermo. Piè di pagina solo con materia e «Pagina N». Nome della docente solo nella fascia gialla. Tondo con il viso centrato. Parole chiave 4 per slide. Al massimo 2 card visibili per slide. Nessun segnaposto. Nessun numero di lezione. Nessun riquadro del docente nell’introduzione animata.
- **Soste (stop.t e stop.t+2 guardati su tutte e 7):** tutte cadono sulla scheda blu giusta, domanda 1 di 5 del quiz giusto (VF: domanda 1 di 10). Il titolo del quiz coincide con l’argomento di `top`.

  | Parte | Sosta | t (s) | Scheda |
  |---|---|---|---|
  | 1 | Q1 | 911,6 | Quiz 1 · La carne |
  | 1 | Q2 | 1899,5 | Quiz 2 · La classificazione della carne |
  | 1 | Q3 | 3242,6 | Quiz 3 · Conservazione, salumi e carne processata |
  | 2 | Q4 | 707,9 | Quiz 4 · Valore nutrizionale e sostenibilità della carne |
  | 2 | Q5 | 1554,6 | Quiz 5 · I prodotti ittici |
  | 2 | Q6 | 2284,9 | Quiz 6 · Molluschi e crostacei |
  | 2 | VF | 2544,2 | Verifica finale, domanda 1 di 10 |

  La Parte 1 non ha la verifica: sta nell’ultima Parte, giusto così.
- **Quiz e verifica:** campionate 123 schede, ogni 4–5 s più +1, +4, +8 e +12 s, su tutti i 6 quiz (5 domande ciascuno) e sulla verifica (10 domande, soglia 80% scritta sulla scheda). Nessuna risposta svelata: niente spunte, niente opzioni verdi, niente «Risposta», niente spiegazione. In `verifica.json` la risposta giusta è sempre tra le 4 opzioni mostrate.
  - **Risposte a campione sul testo della docente:** C.U.D. oltre 95%, colesterolo 60–70 mg, sale fino a 7 g per etto, congelamento almeno −18 °C, zona FAO 37, Anisakis −20 °C per 24 ore, sterilizzazione 115–120 °C per 20–60 minuti, gas serra 20%. Corrispondono alle card.
- **Compiti (Parte 2):**
  - **Struttura:** sigla finale con avviso dei diritti, intro «Compiti» (circa 5,5 s), 5 compiti uno alla volta con il bordo giallo (2691,9–2787 s), riga finale «Svolgi i compiti qui sotto e premi Consegna…» a voce e sullo schermo.
  - **Voce Kore:** nel `.vtt` i 5 compiti e la riga finale sono letti parola per parola.
  - **Pagina:** `CT.ap` della pagina Parte 2 è identico a `compiti.json` (5 su 5, testo uguale). Nella Parte 1 `CT.ap` è vuoto, come previsto.
- **Immagini non deformate:** misurate 20 occorrenze nei video con SIFT e trasformazione affine, contro gli originali di `voci-alb-alimentazione-III-IV-lez05/img` (tutti 1376×768): macello, bovini, tagli, conservazione, salumi, copertina, carne sostenibile, pesce, molluschi, muscolo, spiegone. Scarto tra scala orizzontale e verticale: 0,0–0,1%. **Nessuna deformazione (soglia 3%).** Guardate a occhio anche le figure della docente: nessuna schiacciata.
- **Tagli del docente:** controllate le fini dei 14 pezzi D su `timeline` e `.vtt`. Tutte su frase intera. Ultime parole di esempio:
  - D0 «…nella nostra nutrizione»
  - D1 «…possiamo appunto fare questa classificazione»
  - D2 «…a quella che è la selvaggina»
  - D3 «…il colatello di zibello»
  - D3c «…determinate malattie»
  - D4 «…benessere effettivo sotto tutti i punti di vista»
  - D5 «…agenti patogeni»
  - D6 «…le pannocchie di mare»
  - Introduzione della docente: 168 s, sotto i 3 minuti.
- **Parte 2:** apre con lo spiegone (86,9 s), dopo la sigla. Glossario, ripasso finale e le 5 mappe una dopo l’altra presenti. Le mappe hanno la legenda BES in alto a destra, la domanda come titolo e il testo a circa 38–40 px (passo riga 46 px), quindi sopra i 34 px.
- **Dispensa e mappe:** PDF presenti (dispensa 150 pagine A4, mappe 6 pagine). Non ho controllato né la copertina né il testo invisibile.

**Non verificato**
- Sincronia di labbra e voce (0,04 s) e timbro della voce (−9/−20 dB): non misurati da me, vale solo la tabella del rapporto.
- Pronuncia delle voci Kore con nomi stranieri (SEUROP, Anisakis, Salmonella, IARC, Omega-3, würstel): nessun ascolto.
- Il file scaricabile di Vimeo: confrontata solo la durata, non i frame.
- Accensione delle card su tutte le frasi: ho solo riletto `controllo_10punti.md` della chat. Nessuna misura mia.
- Scatto del jingle del quiz a +0,5 s, trascrizione parola per parola delle voci Kore, bordi sotto 0,03, copertina e testo invisibile della dispensa.
- Card sole oltre 60 s e oltre 90 s: i valori sono presi dal rapporto della chat, non rimisurati.

**Difetti** (nessuno BLOCCANTE)
- [MIGLIORIA] Parte 1 e Parte 2, in tutta la lezione — **accensione delle card della docente fuori sincrono.** Il controllo della chat (14 punti) dà 5 su 14 entro ±1 s e 7 su 14 fuori ±3 s, con scarti da −17 a +15 s (esempi: Parte 1 5:40, 19:41, 24:39, 34:33, 47:46; Parte 2 28:15, 34:11). È dichiarato nel rapporto (punto 8) e non corretto. Le parole della docente sono a posto. Non è tra i bloccanti del §12. Da decidere alla master se tenerlo così.
- [MIGLIORIA] Parte 1 e Parte 2 — **card sola ferma oltre 60 s** nei pezzi della docente, dichiarate dalla chat: Parte 1 D1b 150 s, D1a 94 s, D2a 93 s, D3c 102 s; Parte 2 D5a 152 s e 105 s, D4b 83 s. Il tondo della docente resta in movimento, quindi lo schermo non è fermo, ma la regola Caputi è più severa del limite di 60 s.
- [MIGLIORIA] Parte 1 e Parte 2 — **immagini generiche** al posto dei 4 acquerelli mai arrivati (rapporto, punto 1). Esempi:
  - Parte 1 51:32–51:47, «Lo sapevi? IARC»: usa l’acquerello della conservazione, non carne processata.
  - Parte 2 18:52 e 19:08, «metalli pesanti» e «Salmonella»: usano il banco con la carne (`IMG_COPERTINA`), non il pesce.
  - Parte 2 5:56 e 10:38: il muscolo e l’acquerello della sostenibilità per nutrienti e tracciabilità.

  Non sono immagini di un altro argomento in senso stretto, ma l’abbinamento è debole.
- [MIGLIORIA] Parte 1 e Parte 2 — **soggetti coperti dalla card gialla** in basso negli approfondimenti: il piatto e la pentola del taglio di terza categoria (Parte 1 29:38), la scatola «CARNE» (Parte 1 37:52), il banco (Parte 2 18:52). Lo zoom lento ingrandisce l’acquerello di 1,43–1,46 volte (circa 2–4% tagliato ai bordi). Il muscolo (Parte 1 8:11) tocca il bordo destro. La regola dice «mai tagliate, soggetto intero con margine».
- [MIGLIORIA] Parte 1 5:44, 10:20 e 24:07 — **immagini piccole della docente ingrandite:** muscolo (301×592), macello (875×192), tagli (1112×686, con la filigrana originale). Sono le più deboli del video, dichiarate nel rapporto (punto 9).
- [MIGLIORIA] Parte 1 e Parte 2 — **SEUROP non rispiegata** nel ripasso (Parte 1 31:26 e Parte 2 41:02, «…griglia europea SEUROP»), nel quiz 2 e nel compito 2 (Parte 2 45:22). La regola BES vuole la sigla rispiegata ogni volta che compare. Dichiarato nel rapporto (punto 8 ter).
- [MIGLIORIA] Parte 2 0:43 e 1:18 — **spiegone:** la mappa della Parte precedente è un’immagine piccola e illeggibile accanto alla card.
- [MIGLIORIA] Parte 2 41:52–42:22 — **mappe finali:** ogni mappa resta ferma circa 6 s (pezzi `MF_M1…5` da 6 s, compresa la dissolvenza). La regola dice 4 s, non di più. Sono 2 s in più per mappa, nessuna scheda muta.
- [MIGLIORIA] Parte 2, sosta Q6 (2284,9 s) — **il quiz 6 «Molluschi e crostacei» apre con una domanda sui prodotti ittici in generale** («Perché le proteine dei prodotti ittici sono più digeribili…»), non sull’argomento 6. È contenuto della docente, ma titolo e prima domanda non coincidono.

**Anomalie del materiale della docente** (non toccate, vanno a Sara dalla master; già nel rapporto, sezione 3): «Esistono 12 zone FAO» ma ne sono elencate 9; cappone «3–4 anni» che sembra voler dire mesi; «delbotulino»; 15.400 litri per 1 kg di vitello.

### Storia V · Lez. 4 · La Prima guerra mondiale · 3 Parti · ESITO: BLOCCANTE

Verificato:
- Sha256 pezzi: P2 (3 pezzi) e P3 (4 pezzi) = SHA256.txt, OK. P1: nessuna consegna sul ramo (il ramo revisione-storia-V-lez04 ha solo la P2 v2). Ho usato il video di Vimeo 1253100768 (1080p, modificato 29/12 12:08), sha non disponibile.
- Durata video / CFG.dur: P1 2725,01 / 2724,93; P2 2314,37 / 2314,0; P3 3009,55 / 3010,0. Tutte entro 0,5 s. Vimeo P2 e P3: durata uguale (2314 e 3010).
- controllo_rapido (OCR tesseract assente: stub vuoto; il titolo in copertina «0/3 parole» è un effetto dello stub e l'ho guardato a occhio sul foglio, titolo «La Prima guerra mondiale» ok): P1 DA CORREGGERE solo per pausa muta 44:59 (4,6 s, glossario); P2 DA CORREGGERE solo per pausa muta 38:12 (3,4 s, glossario); P3 ESITO OK. LUFS −16,6 / −16,5 / −16,8; picco −1,0 / −1,3 / −1,5 dBTP; 1920×1080 30 fps. Fogli guardati tutti e tre.
- Soste (fotogrammi a t e t+2, tutte sulla scheda blu giusta, nessuna risposta visibile): P1 Q1 875,03, Q2 1555,57, Q3 2663,27 su Quiz 1-3; P2 Q4 794,33, Q5 1716,67, Q6 2269,57 su Quiz 4-6; P3 Q7 1023,57, Q8 1695,87, Q9 2221,37, Q10 2422,17, Q11 2865,73 su Quiz 7-11, VF 2919,93 su «Verifica finale».
- Punti corretti oggi: P2 pillola a 3 punti (mobilitazione, fronte interno, donne) presente, senza guerra sui mari e armeni; Q6 in pagina = quiz_Q6_P2.json, 5 domande, una sola giusta, domande 4-5 sono parole del docente. P3 ripasso SP3_3 rifatto: 3 card (economia, fronte interno, donne), nessun «già visto» di mari e armeni; in P3 le card «guerra sui mari» e «genocidio» sono sincronizzate col parlato (9:24-13:35). Argomento 6 non è più spezzato male fra P2 e P3.
- QZ in pagina: 12 quiz da 5 domande (Q1-Q11) più VF da 10; ogni domanda ha 3 sbagliate e 1 giusta. Verifica finale in P3, soglia 0,8. Nessuna risposta svelata nel video (le schede quiz mostrano solo titolo).
- Compiti P3: nel video sigla finale con avviso diritti (2923-2928), intro «Compiti» (2928-2931), 4 compiti uno alla volta col bordo giallo (2931-3008). I 4 testi nel video = CT.ap della pagina (cifre). compiti.json ha gli stessi testi con anni in lettere (per la voce) e qualche virgola in più: stesso contenuto. CT vuoto in P1 e P2: giusto.
- Piè di pagina solo materia + «Pagina N»; nome del docente solo nella fascia gialla (fotogrammi: 4:3 con fascia); fondo bianco; schede blu a tutto schermo senza fasce; max 3 card (di fatto 2); nessun numero di lezione; nessuna scheda bianca muta.
- Immagini: a occhio nessuna figura schiacciata o allungata (carte, grafico perdite militari, vignetta Patto di Londra, copertina).

Non verificato:
- Deformazione immagini in misura (non ho confrontato i png originali di voci-storia-V-lez04): solo a occhio.
- Tagli a metà frase: non ho fatto la tabella di 10 fini pezzo. Il vtt è un riconoscimento grezzo del docente; ho letto solo i bordi del ripasso SP3_3 (nel silenzio, come da rapporto) e il passaggio P2 160-300 s.
- Sincronia labbra, timbro, voci Kore (bordi, pronuncia), mappe ramo per ramo e misura px del testo.
- P1 non è nella consegna: non ho confrontato P1 con una versione sul ramo. Titolo copertina letto a occhio solo sul foglio.
- Per P2 e P3 ho controllato i pezzi sul ramo, non il file di Vimeo (stessa durata, dimensione diversa: Vimeo ricodifica).

Difetti:
- [BLOCCANTE] Parte 2, 2:42-5:00 (162-300 s) — dopo la scheda Argomento 4 il docente parla ancora dell'argomento 3: «Ultimo punto le minoranze pacifiste… i socialisti», poi i due fronti. Sullo schermo c'è la slide dei fronti di guerra con nessuna card accesa (la card 1 si accende solo a 5:00). Slide non corrispondente al parlato per circa 2 minuti e 20: il pezzo appartiene a «1914: il casus belli» (P1, già chiuso dal Quiz 3). Decide la master se spostarlo in P1 o ridurlo a miglioria.
- [MIGLIORIA, ma regola §3.4 non rispettata] Parte 3, 49:23-50:09 (fine) — manca la riga finale «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti», né a voce né sullo schermo (ultima voce 3007,8; il video finisce con il compito 4 acceso). Gli altri compiti sono presenti. Se la master la considera «compiti sbagliati», diventa bloccante.
- [MIGLIORIA] Parte 3, 48:39-48:50 — la voce «Per continuare serve almeno l'ottanta per cento… Rispondi con calma a tutte le domande» (cue 2921,96-2930) cade dopo la sosta della Verifica finale (2919,93), cioè sulla sigla finale «Grazie per l'attenzione», dopo che l'alunno ha già fatto il test.
- [MIGLIORIA] Parte 3, pagina — i campi `top` delle tappe in CFG (159,07; 1045,07; 1717,37; 2242,87; 2443,67) sono quelli vecchi: la timeline P3 v2 ha 140,27; 1026,27; 1698,57; 2224,07; 2424,87 (−18,8 s). Dal menu dei capitoli si arriva 19 s dopo la scheda titolo dell'argomento. Le soste sono invece aggiornate bene.
- [MIGLIORIA] Parte 1, 44:59 — pausa muta 4,6 s sulla scheda del glossario (prima di «Ricapitoliamo questa prima parte»).
- [MIGLIORIA] Parte 2, 38:12 — pausa muta 3,4 s sulla scheda del glossario (già nota, non toccata).
- [MIGLIORIA] Parte 2, 2:45 — nel vtt resta un «Ehm. Allora.» del docente (incespicamento da togliere), subito dopo «Andiamo avanti, i fronti di guerra».
- [MIGLIORIA] Parte 3, 49:23-50:09 — compiti su fondo bianco (nota già nota); Quiz 6 domande 4 e 5: la risposta giusta è molto più lunga delle altre (si indovina dalla lunghezza).

## Blocco 2 (ricontrollo leggero)

### Blocco 2 · controllo automatico delle pagine (74 lezioni, 114 Parti) · fatto dalla chat D
Verificato (tutte le Parti): `CFG.vimeo` della pagina esiste su Vimeo e la trascodifica è completa; `CFG.dur` confrontata con la durata Vimeo (tolleranza 2 s); data di caricamento del video; `CT.ap` non vuoto nell'ultima Parte.
Non verificato qui: fotogrammi e soste (a carico degli agenti di gruppo, sezioni seguenti).

Durate diverse (pagina ≠ Vimeo) — BLOCCANTE per soste/durata:
- alb-alimentazione-III-IV-lez10-p1: CFG.dur 4019.35 s, Vimeo 3742 s (diff -277 s), video caricato 2026-12-28T22:32
- moda-ideazione-III-IV-lez07-p1: CFG.dur 3749.8 s, Vimeo 3766 s (diff +16 s), video caricato 2026-12-29T06:15
- moda-tecnologie-III-lez03-p1: CFG.dur 3379.33 s, Vimeo 3511 s (diff +132 s), video caricato 2026-12-28T11:41
- moda-tecnologie-III-lez03-p2: CFG.dur 3182.43 s, Vimeo 3494 s (diff +312 s), video caricato 2026-12-28T11:41

Video su Vimeo NON ricaricato dopo il 28/12 (data prima del 28/12: la correzione potrebbe non essere nel video della pagina; da guardare):
- moda-economia-III-IV-lez03-p1: caricato 2026-12-17T09:38
- moda-economia-III-IV-lez03-p2: caricato 2026-12-17T09:50
- moda-ideazione-III-IV-lez10-p1: caricato 2026-12-26T08:28
- moda-ideazione-III-IV-lez19-p1: caricato 2026-12-27T10:27
- letteratura-V-lez13-p1: caricato 2026-12-06T02:06
- letteratura-V-lez14-p1: caricato 2026-12-06T12:30
- letteratura-V-lez08-p1: caricato 2026-12-05T12:13
- storia-III-lez20-p1: caricato 2026-12-11T20:06
- storia-III-lez09-p1: caricato 2026-12-11T20:21
- storia-V-lez21-p1: caricato 2026-12-07T11:41
- storia-V-lez04-p1: caricato 2026-12-06T19:15
- storia-V-lez07-p1: caricato 2026-12-06T15:42
- storia-V-lez09-p1: caricato 2026-12-06T23:25
- storia-arte-V-lez05-p1: caricato 2026-12-18T11:50
- storia-arte-V-lez05-p2: caricato 2026-12-18T11:54
- storia-arte-V-lez07-p1: caricato 2026-12-18T12:28

Nota: moda-laboratori-III-IV-lez05 nella pagina si chiama `moda-laboratori-III-IV-lez5-pN` (senza zero).
