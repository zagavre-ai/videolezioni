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

### Laboratorio dei servizi enogastronomici · Settore cucina · Lez. 10 · Il ristorante · 2 Parti · ESITO: BLOCCANTE

Verificato:
- Pezzi video: sha256 dei 6 pezzi (3+3) uguali ai file .sha256 → OK. Ultima consegna del ramo `revisione-alb-cucina-III-IV-lez10` (commit 28/12 05:56 «Riconsegna lezione 10»; non ci sono file _vN).
- Durata: P1 5542,73 s = CFG.dur 5542,73 (scarto 0,0); P2 3596,47 s = CFG.dur 3596,47 (scarto 0,0). Vimeo: P1 5543 s, P2 3596 s (creati il 29/12 alle 09:25, quindi dopo la consegna). Non ho scaricato i file Vimeo: coincidono per durata, non so se identici byte per byte. La Parte 1 di 92,4 min è voluta (non è un difetto).
- controllo_rapido.py rifatto sui due video, con stub di tesseract (non installato: OCR di titolo e piè di pagina fatto a occhio sul foglio). P1: ESITO OK (−16,3 LUFS, picco −2,9 dBTP, pause mute nessuna, nessuna schermata ferma oltre 3 min, 1920×1080 30 fps). P2: ESITO OK (−16,5 LUFS, picco −3,1, nessuna pausa muta, 197 MB). Fogli guardati.
- Soste (fotogrammi a t e t+2, guardati):
  | Parte | sosta | t | scheda |
  |---|---|---|---|
  | 1 | Q1 | 1668,01 | blu «Quiz · Gestione manageriale e risorse umane» ✓ |
  | 1 | Q2 | 4312,88 | blu «Quiz · Sicurezza sul lavoro e primo soccorso» ✓ |
  | 1 | Q3 | 5408,43 | blu «Quiz · Approvvigionamento e magazzino» ✓ |
  | 2 | Q4 | 1318,39 | blu «Quiz · Food cost e determinazione del prezzo» ✓ |
  | 2 | Q5 | 2752,40 | blu «Quiz · Innovazione, produzione ed economia circolare» ✓ |
  | 2 | VF | 3019,71 | blu «Verifica di sbarramento · venti domande · 80%» ✓ |
  Tutte sulla scheda giusta, scatto +1,8 s dall'inizio della scheda nella timeline. `top` = inizio del titolo dell'argomento per Q1–Q5; per VF `top` = 1451,8 (inizio dell'argomento 5, uguale a Q5): non è un difetto visibile.
- QZ in pagina: Q1–Q5 = 5 domande ciascuno, 3 opzioni, una sola giusta (la giusta non compare tra le sbagliate); VF = 20 domande, 6 opzioni, soglia 0,8. Risposte controllate a campione con il parlato (qualità totale, customer focus, DVR, otto ore di formazione, food cost 2,40×100/35 = 6,85): coerenti.
- Compiti: CT.ap della Parte 2 = 5 testi, uguali parola per parola a compiti.json (verificato con confronto automatico). Parte 1: ap vuoto (giusto). Nel video (P2 58:33–59:56): sigla finale con avviso dei diritti (5 s, bianco su nero, in basso), poi intro «Compiti» (3,5 s), poi i 5 compiti uno alla volta con bordo giallo, poi riga finale «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.» (visti a 3520, 3540, 3560, 3570, 3580, 3590 s).
- Immagini: originali 1376×768 (ramo voci). Nel video le illustrazioni sono scalate in modo uniforme (scala 0,533 in x e y; misura sul riquadro della figura: scarto 0,2 % a soglia 220). Copertina, approfondimenti (qualità totale, dvr, numeri di emergenza, coltelli, cucina sicura, FIFO, scarti, food cost, CBT, sistemi di produzione) guardati: figure non schiacciate né allungate. Deformazione >3 %: nessuna.
- Struttura: P1 sigla (15 s), copertina con titolo «Il ristorante» e i 5 argomenti, senza riquadro docente; argomenti 1–3 con titolo, docente nel tondo con fascia gialla, «In breve»/approfondimenti, mappa BES con legenda in alto a destra costruita ramo per ramo (visti M2, M3, M4), ripasso, quiz. P2 sigla, spiegone «Ripasso · Parte precedente» (22 s), argomenti 4–5, glossario, ripasso finale, mappa finale, verifica, sigla finale, compiti. Fondo bianco, schede blu a tutto schermo, nome docente solo nella fascia, piè di pagina senza nome, nessun numero di lezione nei fogli.
- Tagli del docente: 24 fini di pezzo (13 in P1, 11 in P2) confrontate con vtt e timeline. 22 su 24 finiscono con frase intera. Misurato anche il livello audio negli ultimi 0,9 s di ogni pezzo: tutti con dissolvenza nel parlato che chiude.
- Quiz e verifica nel video: campionati ogni secondo (rilevamento del verde) su tutte le sequenze di domande delle due Parti.

Non verificato:
- Sincronia labbra/voce (0,04 s), timbro della voce, pronuncia delle voci Kore, tempi delle card a ±1 s, mappe del docente confrontate con quelle originali, sottotitoli (non contano), dispensa e Mappe.pdf (non aperti), scritte delle mappe misurate al pixel (stima a occhio ~33–42 px), card più lunga oltre 90 s (non misurata; il rapporto della chat dice 94 s nell'argomento 1).
- Controllo_rapido: OCR del titolo in copertina «non letto» per mancanza di tesseract; titolo guardato a occhio sul fotogramma (30 s e 36 s): «Il ristorante». Titolo «esatto» della lezione non confrontato con il file del docente.
- Sorgente originale della docente: confronto con il video del docente non fatto.

Difetti:
- [BLOCCANTE] Parte 1, 27:56–30:04 (Q1, domande 1–5) e dopo ogni quiz (Q2 72:02–73:53, Q3 90:17–91:48) — nel video, dopo la scheda di sosta, le domande dei quiz mostrano la risposta: opzione giusta evidenziata in verde e le altre attenuate (visto a 1749 s «Priorità al cliente», 4361 s «Il documento di valutazione dei rischi»). Rilevamento del verde: Q1 1748–1751 e 1800–1803 s, Q2 4360–4364, 4384–4388, 4429–4430 s, Q3 5463–5467, 5492–5495 s (1749 s = domanda 3 del quiz 1).
- [BLOCCANTE] Parte 2, 22:07–24:11 (Q4: verde a 1345–1348, 1368–1371, 1422–1425 s; visto anche a 23:43 nel foglio) e 46:01–47:55 (Q5: 2776–2779, 2799–2802, 2845–2848 s) — stessa cosa: risposta giusta in verde (es. «Il costo degli ingredienti di ogni portata», «6,85 euro» a 23:43).
- [BLOCCANTE] Parte 2, 50:28–58:28 (verifica, 20 domande; verde rilevato in 47 fotogrammi campionati, es. 3072–3075, 3094–3097, 3118–3121 s) — la risposta giusta è evidenziata in verde su tutte le domande della verifica (es. domanda 2 a 51:11, domanda 20 a 58:28 «Consiste nel cuocere cibi sottovuoto…» in verde). Regola «mai le risposte nel video»; stesso difetto già bloccante nelle lezioni B di ieri. Nota: se la pagina copre questi fotogrammi con la sua schermata la master decida; dal video non si può dire.
- [BLOCCANTE da riascoltare] Parte 2, 43:35 (fine del pezzo D5_6, 2615,04 s) — l'ultimo pezzo del docente finisce con «…abbattere gli sprechi e anche i costi perché. Queste sono due sezioni» senza punto e con la dissolvenza dentro il parlato: possibile taglio a metà frase (nella tabella_tagli.md la riga ha il testo vuoto e «sì»). La master riascolti.
- [MIGLIORIA] Parte 1, visto a 6:00, 12:05, 21:40, 33:20 (slide «In breve», ad es. «Il modello delle sei c») e 25:30–26:05 (approfondimento «Che cos'è la qualità totale?», 1530–1565 s) — la card accesa e le ultime card escono dal fondo della slide: la frase letta dalla voce è tagliata sotto il piè di pagina (visto a 1545 s: «Perché il sistema funziona, tutto il personale deve…»). Stesso difetto in Parte 2 (9:00, 20:15, 20:30). Dichiarato dalla chat come «difetto noto non corretto».
- [MIGLIORIA] Parte 2, 21:10–22:00 (mappa 4, M4) — il riquadro «Classificazione costi» copre la legenda BES in alto a destra («esempi e opere», «conseguenze» tagliate).
- [MIGLIORIA] Parte 2, 0:40–1:40 (spiegone, visto a 40 s, 95 s e 1:14) — le mappe di riepilogo sono ridotte in una cornice piccola, quasi illeggibili (testo ben sotto 34 px).
- [MIGLIORIA] Parte 1, 88:50–89:45 (mappa 3, visto a 5340 s) — la mappa occupa solo metà schermo, scritte a circa 33 px (limite 34, stima a occhio).
- [MIGLIORIA] Parte 2, 58:20 (verifica, domanda 20, visto a 3500 s) — con la domanda lunga l'opzione F esce dal fondo dello schermo (testo tagliato).
- [MIGLIORIA] Parte 1 e 2 — nelle slide senza docente («In breve», spiegone, ripasso) manca «Pagina N» nel piè di pagina; nelle slide con docente c'è.
- [MIGLIORIA] Parte 2, 25:30 (1530 s) e altri punti — nelle slide col docente la casella «Parole chiave» a volte è vuota.
- Anomalie del materiale già note nel rapporto (ghiaccio secco, percentuali di bilancio 35/50/15 nella verifica, 6,85): restano come le dice la docente; la master le porti a Sara.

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

# G1 · ricontrollo Alimentazione lez. 1, 10, 11, 12, 16, 3, 4, 8 · 29/12
### Alimentazione · Lez. 1 · Il mondo dell'alimentazione · ESITO: BLOCCANTE
Verificato (video Vimeo 1258394042 / 1258394127, creati 28/12 19:33; fotogrammi presi a distanza da Vimeo 720p):
- Durate Vimeo = CFG.dur: P1 3391 vs 3390,53; P2 2291 vs 2290,6. OK.
- Soste P1: Q1 401,5 · Q2 907,2 · Q3 1731,0 · Q4 2643,9 · Q5 3382,0 (e +2 s): tutte sulla scheda blu «Quiz» con l'argomento giusto. Soste P2: Q6 949,2 · Q7 1558,2 · Q8 1986,3: sulla scheda «Quiz». OK.
- **VF P2 (2125,73 s e +2 s): cade sul carosello delle mappe («Che differenza c'è tra alimentazione e nutrizione?»), NON sulla Verifica.** La scheda «Verifica finale» è a 2176–2180 s; sigla finale 2184–2188; intro Compiti 2192; compiti 1–5 a 2200–2275 s; riga finale a 2288 s. La sosta della pagina non è stata aggiornata.
- Quiz: le schede mostrano solo titolo e «5 domande · serve almeno l'80%»: nessuna risposta svelata. Verifica: solo scheda titolo.
- Compiti: CT.ap = 5 testi = 5 compiti mostrati uno alla volta con bordo giallo + riga finale «Svolgi i compiti qui sotto e premi Consegna…». OK. Sigla finale con avviso diritti prima. OK.
- Difetti di ieri: (1) spiegone P2: card tagliata in basso; (2) ripasso finale P2 con elenco di 8 righe tagliato. Entrambi ANCORA PRESENTI (fotogrammi sotto).
Non verificato: controllo_rapido.py (non rifatto: video non scaricato, controllo leggero), immagini deformate (non misurate), audio/LUFS, giunzioni del docente, foglio fotogrammi della consegna.
Difetti:
- [BLOCCANTE] Parte 2, 01:35–02:10 — spiegone «Ripasso della parte precedente»: l'ultima card («Il fabbisogno energetico… metabolismo basale (MB)…») resta tagliata in fondo e sotto il piè di pagina. Difetto di ieri NON chiuso.
- [BLOCCANTE] Parte 2, 35:16–35:24 (≈2116–2124 s) — «Ripasso finale · Argomento per argomento»: la 7ª riga («Dieta Mediterranea e dieta vegetariana») è sovrapposta al piè di pagina e tagliata; l'8ª («Gli enti dell'alimentazione») non si vede. Difetto di ieri NON chiuso.
- [BLOCCANTE] Parte 2, sosta VF a 35:26 (2125,73 s) — la sosta della verifica cade sul carosello delle mappe; la scheda «Verifica finale» è a 36:16 (≈2176 s). L'alunno risponde alla verifica nel posto sbagliato. Da correggere in pagina (stops VF ≈ 2176).
- [MIGLIORIA] Parte 1, 56:20 (3380 s) — ripasso «Fabbisogno energetico e distribuzione dei pasti»: il titolo va su 2 righe e la seconda («pasti») finisce sotto la prima card.

### Alimentazione · Lez. 10 · Macronutrienti · ESITO: BLOCCANTE
Verificato (Vimeo 1258422570, creato 28/12 22:32, fotogrammi a distanza):
- **Durata Vimeo 3742 s ≠ CFG.dur 4019,35 s (−277 s).** Il video in pagina NON è quello controllato ieri (4019,35 s).
- Il video su Vimeo è un montaggio diverso e vecchio: piè di pagina «Scienza e cultura dell'alimentazione · Pagina 128» (numeri di pagina diversi), schede titolo «Quiz · I nutrienti e i glucidi» con «Cinque domande», ripasso finale a elenco, mappa unica «Come si dividono i nutrienti?» con rami vuoti per più secondi, verifica di sbarramento ridotta a una scheda titolo (3620 s) poi subito i Compiti, compiti con schede su fondo viola scuro.
- Soste della pagina: Q1 1386,3 → scheda Quiz (ok); Q2 2454,6 → docente su slide «I lipidi» (NO); Q3 3556,2 → «Ripasso finale» (NO); **VF 3777,76 > durata del video (3742 s): la sosta non esiste.**
- Compiti: nel video ci sono (5 compiti uno alla volta, bordo giallo, riga finale «Svolgi i compiti…» a 3735 s), ma mancano sigla finale con avviso diritti e intro «Compiti» con jingle nel punto atteso (non visti nei campioni).
Non verificato: controllo_rapido, audio, immagini deformate, giunzioni; non ha senso controllare il resto: il video va sostituito con quello corretto.
Difetti:
- [BLOCCANTE] Parte 1, tutta — Vimeo 1258422570 non è il video corretto (3742 s contro 4019,35 s): stesse sorgenti vecchie del montaggio pre-correzione. Caricare il video del ramo revisione (4019,35 s) o aggiornare pagina e soste.
- [BLOCCANTE] Parte 1, 59:16 (3556 s) e 40:54 (2454 s) — soste Q2/Q3 della pagina non cadono sulla scheda Quiz.
- [BLOCCANTE] Parte 1, 62:57 (3777,76 s) — sosta VF oltre la fine del video: la verifica non parte.
- Difetto di ieri (risposte svelate nei quiz/verifica): nel video attuale non verificabile come chiuso, perché è un altro video; quiz al punto Q1 mostra solo il titolo.

### Alimentazione · Lez. 11 · Micronutrienti · ESITO: MIGLIORIE
Verificato (Vimeo 1258479851, creato 29/12 06:18, nuovo montaggio; fotogrammi a distanza):
- Durata Vimeo 3373 s = CFG.dur 3372,78. OK (il video di ieri durava 3737,9 s: è stato rimontato).
- Soste Q1 405,7 · Q2 957,1 · Q3 1281,1 · Q4 1901,1 · Q5 3047,6 (e +2 s): tutte sulla scheda blu «QUIZ». VF 3257,6 (e +2 s): sulla scheda blu «VERIFICA FINALE · 6 domande». OK.
- Risposte svelate (difetto di ieri): ogni sosta campionata a +0, +2, +6, +12, +20 s: la scheda Quiz dura circa 5 s e poi il video prosegue con l'argomento successivo; nessuna risposta in verde, nessuna spunta, nessuna spiegazione. Verifica: solo scheda titolo. CHIUSO.
- Compiti: CT.ap = 5 testi; nel video sigla finale con avviso diritti (3269 s), intro «COMPITI» (3274–3276 s), compiti 1–5 uno alla volta col bordo giallo (3285–3355 s), riga finale «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.» (3365–3371 s). OK.
- Altri fotogrammi (≈12): fondo bianco, schede blu a tutto schermo, piè di pagina solo materia e «Pagina N», tondo con fascia gialla, mappa con legenda in alto a destra, nessun segnaposto.
Non verificato: frammento «messe in atto.» a fine A4_P1 di ieri (richiede l'ascolto; il montaggio è cambiato e il minuto non corrisponde più: da riascoltare nel punto della frase sulla disidratazione); controllo_rapido.py, audio, immagini deformate, giunzioni.
Difetti:
- [MIGLIORIA] Parte 1, 54:32 (3272 s) — la sigla finale «Grazie per l'attenzione» al fotogramma 3269 s mostra il testo ancora in scrittura («GRAZIE PER L'AT…»): è l'animazione della sigla del kit, non un difetto. Nessuna schermata muta oltre 2,5 s vista.
- [DA ASCOLTARE] Parte 1, circa 28–30 min — possibile coda «messe in atto.» dopo «…situazione già di disidratazione.»: non verificato.

### Alimentazione · Lez. 12 · Alimentazione equilibrata · ESITO: OK
Verificato (Vimeo 1258421939 / 1258421984, creati 28/12 22:28; fotogrammi a distanza):
- Durate Vimeo = CFG.dur: P1 2362 vs 2362,17; P2 3541 vs 3540,83. OK.
- Soste P1: Q1 814,6 · Q2 2359,7 (e +2 s): sulla scheda blu «Quiz 1» / «Quiz 2». Soste P2: Q3 1332,7 · Q4 2546,4 · Q5 3253,8 · VF 3416,3 (e +2/+6 s): sulle schede «Quiz 3/4/5» e «Verifica di sbarramento · 13 domande». OK.
- Nessuna risposta svelata: le schede Quiz e Verifica mostrano solo titolo, «5 domande» e il tasto «Rispondi alle domande» / «Svolgi la verifica».
- Difetto di ieri (schema «La razione alimentare equilibrata» a 38:06 sfocato, scritte ~20 px): ora lo schema a 38:00–38:08 della P2 è ridisegnato in vettoriale, nitido e leggibile. CHIUSO per quello schema. Altri schemi citati da ieri (1, 2, 5, 16, 17) non guardati uno per uno.
- Compiti P2: sigla finale con avviso diritti (3430 s), 5 compiti uno alla volta col bordo giallo (3436–3525 s), riga finale «Svolgi i compiti qui sotto e premi Consegna…» (3535–3540 s). OK.
- Fotogrammi sparsi (≈10): fondo bianco, schede blu, piè di pagina solo materia e «Pagina N», tondo con fascia gialla; nessuna scheda bianca o segnaposto.
Non verificato: intro «Compiti» con jingle (cade fra 3430 e 3436 s, non campionata), controllo_rapido.py, audio, immagini deformate, giunzioni del docente, altri schemi del docente di ieri.
Difetti:
- nessun difetto bloccante visto. Difetto di ieri chiuso (schema a 38:06 P2).

### Alimentazione · Lez. 16 · Alimenti · ESITO: MIGLIORIE
Verificato (Vimeo 1258420949, creato 28/12 22:22; fotogrammi a distanza):
- Durata Vimeo 2739 s = CFG.dur 2738,67. OK.
- Soste Q1 501,7 · Q2 874,3 · Q3 1612,5 · Q4 1990,1 · Q5 2302,8 (e +2 s): tutte sulla scheda blu «Quiz» con l'argomento giusto. VF 2627,1 (e +2 s): sulla scheda blu «Verifica di sbarramento». OK. Nessuna risposta svelata (solo titolo e «5 domande · serve almeno l'80%»).
- Difetto di ieri (approfondimento «Che cosa raccontano le sigle sulle etichette?» bianco per ~60 s, 29:25–30:25): ora a 29:25–30:30 l'animazione c'è: sigle DOP, IGP, STG, DOC/DOCG/IGT, PAT, Slow Food, De.Co. si accendono una alla volta, poi «E il territorio?» con paesaggio, cereali, carni, olio, uva; poi «Ora torniamo dalla professoressa» (30:30). CHIUSO.
- Compiti: CT.ap = 5; nel video compiti 1–5 «Compito N di 5» uno alla volta col bordo giallo (2650–2724 s), riga finale «Svolgi i compiti qui sotto e premi Consegna…» (2732–2738 s). OK. Sigla finale con diritti e intro «Compiti»: non campionati (cadono prima di 2650 s).
- Fotogrammi sparsi (≈10): fondo bianco, schede blu, piè di pagina «Scienza e cultura dell'alimentazione» e «Pagina N», nessuna scheda bianca fissa.
Non verificato: sigla finale + intro Compiti (prima di 2650 s), controllo_rapido.py, audio, immagini deformate, giunzioni.
Difetti:
- [MIGLIORIA] Parte 1, 19:40 (1180 s) e 33:20 (2000 s) — la card della prof è molto più alta del testo (una riga in un riquadro grande, vuoto sotto) mentre la lista si costruisce; regola «card alte quanto il loro testo».
- [MIGLIORIA] Parte 1, 44:10–45:24 — testo dei compiti piccolo (≈28 px) rispetto alle altre lezioni.
- Difetto di ieri chiuso: sì.

### Alimentazione · Lez. 3 · I cereali · ESITO: BLOCCANTE
Verificato (Vimeo 1258420820 / 1258420877, creati 28/12 22:21; fotogrammi a distanza):
- Durate Vimeo = CFG.dur: P1 3147 vs 3146,97; P2 1681 vs 1680,51. OK.
- Soste P1: Q1 567,8 · Q2 851,1 · Q3 1266,2 · Q4 2041,6 · Q5 2787,0 · Q6 3131,7 (e +2 s): tutte sulla scheda blu «Quiz». Soste P2: Q7 559,7 · Q8 968,5 · Q9 1422,3 (e +2 s): «Quiz»; VF 1570,8 (e +2 s): scheda blu «Verifica finale». OK.
- Nessuna risposta svelata (schede con solo titolo e «Cinque domande · serve almeno l'80%»).
- Compiti P2: sigla finale con diritti (1582 s), intro «Compiti» (1585–1587 s), 5 compiti uno alla volta col bordo giallo (1590–1665 s), riga finale (1675–1680 s). OK.
- Difetto di ieri 1 (foto del riso non caricate, 48:55–49:17): ANCORA PRESENTE.
- Difetto di ieri 2 (mappa 3 «Che cosa sono il frumento, gli sfarinati e la molitura?», scritte troppo piccole): ANCORA PRESENTE, mappa identica, tutta in una schermata.
Non verificato: controllo_rapido.py, audio, immagini deformate, giunzioni del docente, foglio dei fotogrammi.
Difetti:
- [BLOCCANTE] Parte 1, 48:55–49:17 (≈2938–2957 s) — slide «Classificazione del riso (Unione Europea)»: le 4 foto (Riso tondo, medio, lungo A, lungo B) non si caricano, restano 4 riquadri vuoti con icona di immagine rotta e solo le didascalie. Difetto di ieri NON chiuso.
- [BLOCCANTE] Parte 1, 32:10–33:23 (1930–2003 s) — mappa 3: 4 rami fitti in una sola schermata, scritte ≈27 px (sotto 30 px, sotto i 34 della regola mappe). Difetto di ieri NON chiuso.

### Alimentazione · Lez. 4 · Il mondo vegetale · ESITO: BLOCCANTE
Verificato (Vimeo 1258421518 / 1258421714, creati 28/12 22:25–22:26; fotogrammi e audio a distanza):
- Durate Vimeo = CFG.dur: P1 2958 vs 2958,17; P2 1836 vs 1836,33. OK.
- Soste P1: Q1 1189,1 · Q2 2171,0 · Q3 2892,0; P2: Q4 456,2 · Q5 929,6 · Q6 1455,6 · VF 1638,1 (e +2 s): cadono sulla schermata del quiz («Metti alla prova · Quiz N», domanda 1) o, per VF, «Verifica di sbarramento», fondo blu. OK. (Qui il quiz è una scheda di domande, non la scheda titolo.)
- Difetto di ieri 1 (risposte dei quiz svelate in verde con spiegazione): campionati Q1, Q3 (P1), Q4 e VF (P2) a +6, +12, +24, +36 s dopo la sosta: nessuna opzione in verde, nessuna spunta, nessuna spiegazione. CHIUSO sui campioni (non tutte le domande di Q2, Q5, Q6 viste).
- Difetto di ieri 2 (cinque mappe senza voce Kore): ANCORA PRESENTE. Misurato il volume nei tratti delle mappe: media −37,6…−40,1 dB (max −13…−15 dB) contro −18,7/−19,6 dB nei tratti con voce. Le mappe si costruiscono ramo per ramo (visto) ma in silenzio, solo musica.
- Compiti P2: sigla finale con diritti (1745–1749 s), intro «Compiti» (1751 s), compiti elencati uno alla volta con bordo giallo, riga finale «Svolgi i compiti qui sotto e premi Consegna…» (1832 s). OK.
- Il video non è stato rimontato dopo il controllo di ieri (Vimeo 28/12 22:25).
Non verificato: controllo_rapido.py, immagini deformate, giunzioni del docente, tutte le domande di Q2/Q5/Q6, altri fotogrammi di struttura.
Difetti:
- [BLOCCANTE] Parte 1, 18:48–19:26 (1127,9 s, 26 s) — mappa «Come si classificano gli ortaggi?» senza voce Kore. Difetto di ieri NON chiuso.
- [BLOCCANTE] Parte 1, 35:01–35:39 (2101,2 s, 38 s) — mappa «Come si cuociono gli ortaggi…?» senza voce.
- [BLOCCANTE] Parte 1, 46:58–47:35 (2818,5 s, 37 s) — mappa «Come si classifica e come si conserva la frutta?» senza voce.
- [BLOCCANTE] Parte 2, 14:22–14:59 (862,2 s, 37 s) e 23:17–23:43 (1397,6 s, 26 s) — altre due mappe senza voce. Il ripasso (spiegone) di P2 che le riusa va ricostruito.
- Difetto «risposte svelate»: chiuso sì.

### Alimentazione · Lez. 8 · Dolci e condimenti · ESITO: OK
Verificato (Vimeo 1258421122, creato 28/12 22:23; fotogrammi a distanza):
- Durata Vimeo 3420 s = CFG.dur 3419,67. OK.
- Soste Q1 647,6 · Q2 1052,1 · Q3 1509,1 · Q4 2099,1 · Q5 2487,1 · Q6 3022,9 (e +2 s): sulla scheda blu «Quiz» con l'argomento giusto (zucchero, miele, dolcificanti, gelato e cioccolato, dolciumi, sale e aceto). VF 3315,0 (e +2 s): scheda blu «Verifica finale · 8 domande». OK. Nessuna risposta svelata (solo titolo e «5 domande · serve almeno l'80%»).
- Difetto di ieri («Lo sapevi?» sul sale dentro l'approfondimento «Dal vino all'aceto»): ora, a 2762–2790 s (46:02–46:30), l'approfondimento mostra solo contenuti dell'aceto («Fermentazione acetica dell'alcol etilico, batteri del genere Acetobacter», «Alcol etilico → Aldeide», «Sostanze volatili: acetato di etile, etanale…»). La scheda sul sale non c'è più. CHIUSO. (Il video è stato rimontato: Vimeo 3420 s, ieri 3433,7 s.)
- Compiti: intro «Compiti» (3325 s), 5 compiti «Compito N di 5» uno alla volta col bordo giallo (3332–3405 s), riga finale «Ora tocca a te · Svolgi i compiti qui sotto e premi Consegna…» (3412–3418 s). OK.
Non verificato: sigla finale con avviso diritti (prima di 3325 s, non campionata), controllo_rapido.py, audio, immagini deformate, giunzioni, foglio fotogrammi.
Difetti:
- nessun difetto bloccante visto. Difetto di ieri chiuso.


Gruppo G2 · ricontrollo leggero (Blocco 2) · fotogrammi dal video Vimeo della pagina (720p, 1080p dove serve). Durata Vimeo = CFG.dur (±2 s) in tutte le Parti (vimeo74.json). Tutte le Parti ricaricate il 28 o 29/12, tranne Cucina 2 Parte 2 e Cucina 4 (caricate il 28/12 alle 11:3x: stesso video di ieri; le correzioni, se ci sono, sono nella pagina).
Non fatto in tutto il gruppo: ascolto delle voci, trascrizione (niente whisper qui), sincronia, timbro. I tagli a metà frase del docente non sono verificabili senza trascrizione.

### Chimica · Lez. 5 · Fibre vegetali · ESITO: MIGLIORIE
Verificato: durata P1 2596,66 / P2 2935,68 = Vimeo. Soste: P1 Q1–Q3 (291,13 / 1471,8 / 2503,87) e P2 Q4–Q7 + VF (830,26 / 1422,67 / 2089,41 / 2571,62 / 2768,02) tutte su scheda blu (Quiz o Verifica). Risposte svelate: CHIUSO. Fotogrammi a +0, +2, +8, +20, +40, +60 s da ogni sosta e su tutte le domande della verifica: niente ✓, niente opzione verde, niente spiegazione. Compiti P2: 4 compiti (uguali a CT.ap), «Primo…Quarto compito» a bordo giallo, riga finale «Svolgi i compiti qui sotto e premi Consegna…» a 48:52; sigla finale con avviso diritti a 47:40; intro «Compiti» a 47:46. Spiegone in apertura P2 presente. Piè di pagina solo materia e «Pagina N».
Non verificato: pause mute (6 finestre di ieri), tagli del docente, mappe ≥34 px, voci.
Difetti (difetto di ieri: CHIUSO sì):
- [MIGLIORIA] Parte 2, 1:01 — spiegone: ultima card ancora sul piè di pagina («scotolatura e la pettinatura»), come ieri.
- [MIGLIORIA] Parte 2, 46:16, 46:28, 46:40, 46:48, 47:10, 47:38 — verifica: la quinta opzione tocca il piè di pagina (testo tagliato).
- [MIGLIORIA] Parte 1, 7:05 — card «maturazioni Maturazioni» (ripetizione); 22:32 card finisce «…fanno riferimento alla.» (ancora presenti).

### Chimica · Lez. 11 · Coloranti e stampe · ESITO: BLOCCANTE
Verificato: durata 3438,53 = Vimeo 3438. Soste Q1–Q5 e VF (693,72 / 1234,98 / 1932,55 / 2572,79 / 3062,05 / 3363,99) su scheda blu Quiz/Verifica; nessuna risposta svelata. Compiti 5 (uguali a CT.ap), bordo giallo, riga finale «Svolgi i compiti…» a 57:17; intro «Compiti» presente. Mappa finale e ripasso finale presenti.
Non verificato: voci, tagli, mappe in pixel.
Difetti (difetto di ieri: NON chiuso):
- [BLOCCANTE] Parte 1, 0:20–1:00+ — copertina: al posto dell'acquerello c'è ancora il segnaposto «acquerello in arrivo: IMG_COPERTINA» (visto a 0:30, 0:40, 1:00; a 0:20 compare l'immagine dei filati, poi torna il segnaposto).
- [MIGLIORIA] Parte 1, 56:11–56:33 — sigla finale: scheda nera «GRAZIE PER L'ATTENZIONE» con avviso diritti piccolo (non la sigla del kit), come ieri.
- [MIGLIORIA] Parte 1, 30:30 e 41:15 — immagini degli approfondimenti piccole (pianta, telaio), come ieri.
- [MIGLIORIA] Parte 1, 55:48 — mappa finale in costruzione: non ho guardato i 4 s di tenuta.

### Cucina · Lez. 1 · Le carni · ESITO: MIGLIORIE
Verificato: durata P1 2699,78 / P2 2905,77 = Vimeo. Soste P1 Q1–Q4 (583,57 / 1258,07 / 2067,5 / 2697,97) e P2 Q5–Q8 + VF (820,2 / 1171,6 / 1921,23 / 2640,4 / 2824,2) su scheda blu «Mettiti alla prova» / «Verifica di sbarramento»; nessuna risposta svelata nei fotogrammi a +0…+90 s. Ripasso finale P2 (46:00–47:02): ora tutte e 8 le voci entrano e vengono evidenziate (CHIUSO). Compiti P2: 5 (uguali a CT.ap), uno alla volta, riga finale a 48:24. Titolo «Le carni» in copertina.
Non verificato: taglio P1 4:28 («…tempistiche più lunghe. Infine.»: serve la trascrizione); sigla finale con diritti e intro «Compiti» di P2 (tra 47:12 e 47:24 non ho fotogrammi); voce V_VERIFICA («quindici domande»); schermo fermo oltre 90 s (22:35 / 26:05 di P2).
Difetti:
- [MIGLIORIA] Parte 1 e 2 — immagini degli approfondimenti piccolissime (miniatura), come ieri.
- [MIGLIORIA] Parte 1, 0:15 — sigla con «LABORATORI…» al plurale, come ieri.
- [MIGLIORIA] Parte 2, 47:18–48:25 — compiti senza «Pagina N» nel piè di pagina.

### Cucina · Lez. 2 · Prodotti ittici · ESITO: BLOCCANTE
Verificato: durata P1 2254,7 / P2 2796,1 = Vimeo. Soste P1 Q1–Q4 (576,22 / 1300,69 / 1756,32 / 2251,96) e P2 Q5–Q9 + VF (702,35 / 1040,68 / 1653,18 / 2215,37 / 2649,14 / 2715,67) su scheda blu; nessuna risposta svelata. Compiti P2: 5, uno alla volta, riga finale a 46:35. P1 è un video nuovo (29/12 06:13); P2 è lo stesso di ieri.
Non verificato: voci, tagli, pausa muta finale (coda 0,2 s).
Difetti (immagini non corrispondenti: 1 chiuso, 2 aperti):
- [CHIUSO] Parte 1, 20:40–21:17 — AP2 ora mostra il tonno e gli azzurri (21:00) e poi il rombo (21:15) in sintonia con la voce.
- [BLOCCANTE] Parte 1, 36:20–36:55 — AP4 «Come si procura il pesce…»: l'immagine è ancora l'acquacoltura (gabbie) anche mentre il testo parla di vendita diretta, grande distribuzione e mercati ittici (36:30). Come ieri; è il più dubbio dei due, decide la master.
- [BLOCCANTE] Parte 2, 16:18–16:40 — AP6 «Un parassita che può annidarsi nelle carni del pesce…» (Anisakis): immagine di cassetta di sardine e sacchetto sottovuoto, non del parassita. Come ieri (stesso video).
- [MIGLIORIA] Parte 1, 0:30 — sigla «LABORATORI…» plurale; tondo sfocato (sorgente piccola), come ieri.

### Cucina · Lez. 3 · Pasticceria · ESITO: BLOCCANTE (1 punto dubbio)
Verificato: durata P1 3226,93 / P2 2773,0 = Vimeo. Soste P1 Q1–Q5 (864,1 / 1368,09 / 1658,28 / 2197,84 / 3219,82) e P2 Q6–Q10 + VF su scheda blu «Quiz»/«Verifica finale»; nessuna risposta svelata. Compiti P2: 5 (uguali a CT.ap), riga finale «Svolgi i compiti…» a 46:11–46:13.
Chiusi: copertina P1 ora con titolo e argomenti interi (0:20–0:52, CHIUSO); coda muta P2: audio 2773,06 s = video, ultima pausa 1,2 s (CHIUSO, ieri 7 s).
Non verificato: voce/trascrizione, quindi il taglio qui sotto non è deciso.
Difetti:
- [BLOCCANTE?] Parte 2, 33:55–34:00 — il pezzo D9b chiude su silenzio (0,8 s a 2035,2–2036) subito dopo la card «Per i soggetti affetti da celiachia si utilizzano farine prive di glutine classificate per origine:»; la card seguente «Farine di cereali: come mais, riso, miglio e sorgo» non viene mai accesa. Sembra una frase non finita come ieri; serve l'ascolto (nessuna trascrizione disponibile qui).
- [MIGLIORIA] Parte 1, 25:25 — l'approfondimento dell'argomento 3 non c'è (a 25:22 slide, a 25:25 dissolvenza a nero, a 25:35 slide successiva).
- [MIGLIORIA] Parte 1, 33:00 — tondo vuoto (cerchio senza viso) per circa 1 s; anche in dissolvenza a 25:25.
- [MIGLIORIA] Parte 1, 0:00 — sigla con parentesi quadre, come ieri.

### Cucina · Lez. 4 · Gastronomia internazionale 1 · ESITO: MIGLIORIE
Verificato: durata 3612,1 = Vimeo 3612. Soste corrette (CHIUSO): Q1–Q8 (493,9 / 733,2 / 1154,44 / 1611,8 / 2065,7 / 2607,7 / 2916,87 / 3282,2) e VF 3509,98 cadono tutte sulla scheda «Quiz» / «Verifica finale» a t e t+2 s (ieri erano sbagliate di ~10 s). Nessuna risposta svelata. Compiti: 5 (uguali a CT.ap), uno alla volta, a 58:57–1:00:00. Spiegazione siglata «BBQ ribs» non rivista.
Non verificato: timeline_Parte1.json e scheda_pubblicazione (ramo consegna non scaricabile da qui; ieri non erano allineati); sigla finale con diritti (tra 58:50 e 58:57 non ho fotogrammi; c'è «Buono studio!» a 58:48–58:50); voci.
Difetti:
- [MIGLIORIA] Parte 1, 56:00 — glossario: testo ~30 px, l'evidenziazione taglia in basso «portate.» (misurato su 1080p), al limite.
- [MIGLIORIA] Parte 1, 58:00 — ripasso finale con testo piccolo (visto a miniatura, non misurato).

### Cucina · Lez. 8 · Menù · ESITO: MIGLIORIE
Verificato: durata P1 2481,0 / P2 2467,0 = Vimeo. Soste P1 Q1/Q2 (1517,2 / 2386,2) e P2 Q3/Q4/VF (1124,1 / 2026,1 / 2252,5) su scheda blu. Risposte svelate: CHIUSO. Ho guardato P1 40:46–41:16 (ieri: ✓ verde a 41:00–41:21: ora solo le opzioni, ultimo fotogramma a 41:16,2) e P2 33:46–34:46, e tutta la verifica (domande 6 e 8 a 39:10 / 39:40: nessuna «La risposta giusta è…»). Compiti P2: 5 (uguali a CT.ap), riga finale a 40:52.
Non verificato: «ehm» a P1 19:20; sigla finale con diritti e intro «Compiti» (tra 39:40 e 39:52 nessun fotogramma); pronuncia «à la carte».
Difetti:
- [MIGLIORIA] Parte 2, 35:50 — glossario: l'ultima card («Action plan») tocca il piè di pagina, come ieri.
- [MIGLIORIA] Parte 2, 0:30 — spiegone solo a card di testo, senza immagini, come ieri.
- [MIGLIORIA] Parte 2, 39:52–40:52 — compiti senza «Pagina N» nel piè di pagina, come ieri.
- [MIGLIORIA] Parte 1 e 2, sigla con «LABORATORI…» plurale, come ieri.

### Economia · Lez. 1 · Attività economica · ESITO: BLOCCANTE (1 punto da decidere)
Verificato: durata P1 2496,27 / P2 2563,72 = Vimeo. Soste P1 Q1–Q4 (855,55 / 1445,07 / 1924,67 / 2493,6) e P2 Q5–Q8 + VF (626,89 / 1110,34 / 1737,04 / 2329,16 / 2497,21) su scheda blu a t e t+2 s. Compiti P2: 6 (uguali a CT.ap) elencati sullo schermo a 41:57–42:43, riga finale «Svolgi i compiti…» a 42:37.
Chiusi (ieri BLOCCANTI):
- Parte 2, mappa «contratti e mercati» (17:25–17:40): ora entra nello schermo con tutti i rami.
- Parte 2, mappa «grafici e calcoli» (37:50–38:05): entra nello schermo.
- Parte 2, ripasso finale «Gli otto argomenti» (40:10–41:13): tutti gli otto argomenti visibili, uno alla volta.
- Parte 1, organigramma (39:15–40:00): testo ~40 px (misurato su 1080p), «DIREZIONE AZIENDALE» intera; card «Caso aziendale Fabi» dentro lo schermo.
- Parte 2, mappa finale (41:20–41:45): ora 6 rami (Maslow, Beni e servizi, Attività economica, Azienda, Contratti e mercati, Grafici e calcoli).
Difetti ancora aperti:
- [BLOCCANTE, regola da decidere] Parte 2, 22:15–23:55 e 31:00–33:10 — tabelle del docente con testo ~26 px (misurato a 23:20 su 1080p), sotto i 30 px. Come ieri; la master decide se la regola vale per le tabelle riprese dal docente.
- [MIGLIORIA] Parte 1 e 2, tutte le schede quiz e «Verifica di sbarramento» (14:15, 24:05, 32:04, 41:33; 10:26, 18:30, 28:57, 38:49, 41:37) — l'etichetta gialla «QUIZ» / «VERIFICA FINALE» si sovrappone alla riga sotto (scritte accavallate), come ieri.
Non verificato: tabelle P1 oltre il fotogramma a 39:58; voci; tagli.

### Economia · Lez. 3 · Marketing · ESITO: BLOCCANTE
Verificato: Vimeo = CFG.dur (P1 2069 s, P2 2513 s); fotogrammi a stop.t e +2 sulle schede blu Quiz giuste (P1 Q1 11:02, Q4 34:21; P2 Q5 12:24, Q7 24:37) e sulla «Verifica di sbarramento» (VF 40:43, 7 domande); nessuna risposta svelata (le schede Quiz sono brevi, 3–4 s, poi si passa all'argomento); P2 compiti: 5 compiti uno alla volta con bordo giallo, CT.ap della pagina = 5; sigla finale con diritti dopo i compiti; 8 fotogrammi sparsi per Parte (fondo bianco, piè di pagina solo materia + «Pagina N», tondo con fascia gialla, max 3 card, mappe con legenda e domanda come titolo, ripasso finale, mappa finale): niente di nuovo rotto.
Non verificato: audio (timbro, pause, voci Kore, giunture a metà frase), voce che legge i compiti e la riga finale, bordo giallo a 10 punti, pause mute.
Difetti:
- [BLOCCANTE, ancora presente] Parte 1 2:00, 15:00, 23:20 e Parte 2 (tutta la lezione) — nel tondo il viso della prof sta nella metà bassa, la metà alta è parete, mento a filo del bordo: non centrato (come ieri).
- [Video non ricaricato] Vimeo creato il 17/12 (P1 09:38, P2 09:50): non contiene nessuna correzione del 28–29/12; i difetti di ieri sono tutti ancora lì.
- [MIGLIORIA, ancora presente] Parte 2 0:20–1:00 — spiegone: solo 3 schede di testo («Quello che abbiamo visto»), 0:20 scheda vuota con solo il titolo, nessuna immagine o mappa della Parte 1.
- [MIGLIORIA, ancora presente] Parte 2 40:52–41:49 — intro Compiti e compiti prima della sigla finale con diritti (ordine invertito rispetto al §11); la riga finale «Svolgi i compiti qui sotto…» non compare scritta sullo schermo.
- [MIGLIORIA, ancora presente] Parte 1 8:37 — approfondimento con scheda quasi vuota (solo titolo «APPROFONDIMENTO», nessuna illustrazione) nel fotogramma campionato.

### Economia · Lez. 4 · Strategia · ESITO: MIGLIORIE
Verificato: Vimeo = CFG.dur (P1 3221 s, P2 2341 s; video ricaricato il 29/12 00:37); soste prima e ultima (P1 Q1 12:55 e Q6 52:12; P2 Q7 11:52 e VF 31:19) a stop.t e +2 su schede blu giuste (Domanda 1 di 5 / Verifica finale 1 di 8); nessuna risposta svelata: tutte le 9 schede quiz a +3/+25/+60 s e la verifica (domande 1, 2, 5, 6, 7, 8, ogni 15 s) senza «✓», senza opzione evidenziata, senza «Risposta corretta»; verifica domanda 6 (35:25–36:16): opzione F intera, margine sopra il piè di pagina; compiti 5 uno alla volta + riga «Svolgi i compiti qui sotto e premi Consegna…» a 38:58, CT.ap = 5; sigla finale con diritti prima dell'intro Compiti (37:55); fotogrammi sparsi P1/P2: piè di pagina solo materia + Pagina N, tondo piccolo con fascia gialla, max 5 parole chiave, card ≤3.
Non verificato: audio (timbro, pause, giunture, voci Kore), voce dei compiti, bordo giallo a 10 punti, immagini deformate (ieri nessuna).
Difetti:
- Difetti di ieri CHIUSI: risposte con «✓» nei quiz P1 e P2 e nella verifica; opzione F della domanda 6 tagliata e sul piè di pagina.
- [MIGLIORIA, ancora presente] Parte 1, 23:05 (fine costruzione mappa «Come si sviluppa il processo decisionale d'acquisto?») — nel riquadro «Dissonanza cognitiva» il testo esce dal bordo («psicologico», «coinvolgimen…», «differenziazio…» tagliati).
- [MIGLIORIA, nuovo] Parte 2, 0:25 (ripasso mappe) — mappa «Come si comporta il consumatore quando acquista?»: un connettore dalla radice esce a destra oltre la mappa e il riquadro «Fattori d'influenza» tocca il piè di pagina («Pagina 21» coperto).
- [MIGLIORIA, dubbio] Parte 1, 1:36 e 6:26 — card con maiuscole a metà frase («…quindi La società stessa Abbiamo…»): trascrizione verbatim, non frasi pulite.

### Economia · Lez. 6 · Prezzo e distribuzione · ESITO: MIGLIORIE
Verificato: Vimeo = CFG.dur (P1 2466 s, P2 2339 s; video ricaricato il 29/12 06:12, nuovo montaggio); soste prima e ultima (P1 Q1 6:02 e Q5 40:58; P2 Q6 5:21 e VF 37:43) a stop.t e +2 sulle schede blu «Quiz · 5 domande» / «Mettiti alla prova» (anche Q3 12:09 e Q8 13:08); nessuna risposta svelata sulle schede di soste; compiti: intro «Compiti» 37:59, 6 compiti uno alla volta con bordo giallo, riga finale «Svolgi i compiti qui sotto e premi Consegna…» a 38:56, CT.ap = 6, sigla finale e diritti non inquadrati nei fotogrammi campionati (ultimi 3 min cadono sui compiti; la sigla segue); spiegone P2 con 5 mappe + immagini della Parte 1 (0:30–1:30); fogli sparsi 8+8 fotogrammi: fondo bianco, piè di pagina solo materia + Pagina N, max 3 card, mappe con legenda e domanda come titolo; immagini deformate: misurate sui fotogrammi 1080p contro scambio/…/img: copertina 0,945 vs 0,948, IMG_T01 0,652 vs 0,646, IMG_T03 1,515 vs 1,488 (scarto ≤2%, ≤4% con soglia stretta per il rumore): NON deformate; a vista proporzioni giuste.
Non verificato: audio (timbro, pause, giunture a metà frase del docente tra card e approfondimento, voci Kore), voce dei compiti, bordo giallo a 10 punti, sigla finale con diritti a fine P2 (non inquadrata).
Difetti:
- Difetti di ieri CHIUSI: etichette gialle sovrapposte nell'approfondimento «Prezzo e posizionamento nella moda» (39:25–40:00: ora «fino a 10 volte la media» e «fino a 5 volte» impilate, leggibili); spiegone P2 ora con le mappe; immagini «deformate»: la misura di ieri era sbagliata (le tre immagini sono in proporzione).
- [MIGLIORIA, ancora presente] Parte 2, 9:44, 15:35, 21:26 e 27:17 — nel tondo il viso sta in basso, mento a filo del bordo, sopra parete (nella Parte 1, 1:14 e 16:26, il viso è più centrato).
- [MIGLIORIA, nuovo] Parte 1, 21:15 (approfondimento «Metodi di determinazione del prezzo») — card con numeri e importi scritti in lettere («trentacinque euro», «sessantamila euro», «ottantaquattro euro e cinquanta») mentre sullo schermo vanno in cifre; la card a 16:26 li ha in cifre.
- [MIGLIORIA, dubbio] Parte 1, 4:55, 10:16 e 21:15 — nei «Lo sapevi?» l'illustrazione occupa un pannello alto ma la figura è piccola (circa un quinto del pannello), molto spazio vuoto.

### Economia · Lez. 7 · Promozione · ESITO: MIGLIORIE
Verificato: Vimeo = CFG.dur (3460 s; video ricaricato il 28/12 22:23, nuovo montaggio); soste Q1 7:25, Q2 23:29 e VF 56:29 a stop.t e +2 sulle schede blu «Quiz N» / «Verifica finale» (6 domande); ripasso finale (55:10–55:50): ora 6 card su due pagine, «Sesto argomento. Il web marketing strategico…» visibile e leggibile, nessuna sovrapposizione col piè di pagina; pillole (23:00, 44:00, 53:10): card entro il margine, nessuna sul piè di pagina; mappa finale intera a 56:25 leggibile (testo ≈34 px); sigla finale con diritti 56:40, poi compiti («Rispondi alle seguenti domande»), 6 compiti con bordo giallo, riga «Svolgi i compiti qui sotto e premi Consegna…» a 57:37, CT.ap = 6; 8 fotogrammi sparsi: fondo bianco, tondo centrato con fascia gialla, piè di pagina solo materia + Pagina N, max 3 card, parole chiave ≤5; immagini deformate: ieri nessuna, non rimisurate.
Non verificato: audio (timbro, pause, giunture, voci Kore, voce dei compiti), bordo giallo a 10 punti, quiz a +25/+60 s (risposte svelate: non era un difetto di ieri; i fotogrammi delle soste sono schede titolo senza risposte).
Difetti:
- Difetti di ieri CHIUSI: ripasso finale con 5 argomenti su 6 e card sul piè di pagina; 5 card sul piè di pagina nelle pillole.
- [MIGLIORIA, ancora presente] Parte 1, 22:40 e 56:05–56:15 — durante la costruzione la mappa è ingrandita e le ultime file di riquadri sono tagliate dal fondo/piè di pagina («Scambio spontaneo di informazioni tra…», «DEFINIZIONE / MIX PROMOZIONALE» a metà); la mappa intera finale (56:25) è completa.
- [MIGLIORIA, dubbio] Parte 1, 55:55 — la scheda «La mappa della lezione: Promozione» resta quasi vuota (solo titolo) per alcuni secondi prima che compaia il primo riquadro.

### Economia · Lez. 8 · Marketing online · ESITO: OK
Verificato: Vimeo = CFG.dur (3513 s; video ricaricato il 29/12 06:13, nuovo montaggio); soste Q1 5:45, Q3 11:18, VF 57:20 a stop.t e +2 sulle schede blu «Quiz · …» e «Verifica finale» (schede titolo brevi, nessuna risposta); ripasso finale «Tutta la lezione, argomento per argomento» (56:02–56:50): 7 card su due pagine, tutte dentro lo schermo (3+… e «YouTube, LinkedIn…» + «Il caso Hermès…»), nessuna sul piè di pagina; glossario 55:32, mappa finale costruita ramo per ramo (57:02–57:17), poi verifica 57:20, sigla con diritti 57:25, intro «Ora tocca a te · Compiti» 57:29, 5 compiti uno alla volta con bordo giallo e riga «Svolgi i compiti qui sotto e premi Consegna…» (58:30–58:32), CT.ap = 5; 8 fotogrammi sparsi: fondo bianco, tondo centrato con fascia gialla, piè di pagina solo materia + Pagina N, max 3 card, parole chiave ≤5, mappa Piattaforme social a 48:00 leggibile.
Non verificato: audio (timbro, pause, giunture, voci Kore, voce dei compiti), bordo giallo a 10 punti, immagini deformate (ieri nessuna, non rimisurate), risposte nei quiz oltre le schede titolo.
Difetti:
- Difetto di ieri CHIUSO: ripasso finale con 7 card di cui la sesta sul piè di pagina e la settima mai visibile (ora ci sono tutte e 7).
- Nessun difetto nuovo.

### Ideazione · Lez. 10 · Il costume extraeuropeo · ESITO: MIGLIORIE
Verificato: Vimeo = CFG.dur (P1 3750 s, P2 3646 s); P1 caricato il 26/12 08:28 (prima del 28/12; P1 non aveva bloccanti ieri), P2 ricaricato il 29/12 06:16; soste P1 Q1 14:56, Q2 24:17, Q4 62:28 (1,8 s prima della fine del video: il +2 s cade oltre la fine, scheda blu giusta) e P2 Q5 5:40, Q6 15:31, VF 59:11 a stop.t su schede blu Quiz/Verifica giuste; nessuna risposta svelata (schede titolo, nessuna spunta); COMPITI (P2): sigla con diritti 59:15, intro «Compiti» 59:25, primo…quinto compito uno alla volta con bordo giallo (59:35–60:35, ogni compito su schermo), riga finale «Svolgi i compiti qui sotto e premi Consegna…» scritta a 60:42, CT.ap della pagina (letto da gh-pages) = 5 compiti, uguali per testo a quelli mostrati (il conteggio automatico di pages74.json dava 6: non spiegato, la pagina ne contiene 5); spiegone P2 0:16–1:08: titoli, immagini e testi coerenti (India, Cina, costume cinese, Giappone) e scheda non più vuota; glossario con lista a destra, ripasso finale 9 argomenti, mappa finale costruita ramo per ramo; 8+8 fotogrammi sparsi: fondo bianco, piè di pagina solo materia (+ Pagina N), tondo con fascia gialla, max 3 card, parole chiave ≤5.
Non verificato: audio (timbro, pause, giunture, voci Kore, voce dei compiti), bordo giallo a 10 punti, immagini deformate (ieri nessuna: non rimisurate; a vista figure in proporzione).
Difetti:
- Difetti di ieri CHIUSI: compiti 3, 4, 5 e riga finale non visibili (ora tutti e 5 visibili); spiegone sfasato rispetto alla voce.
- [MIGLIORIA, ancora presente] Parte 1, 23:04 — nell'approfondimento «Come nasce la seta cinese?» la card scrive «duemilaseicentosettantasette avanti Cristo» in lettere (sullo schermo: 2677 a.C.).
- [MIGLIORIA, ancora presente] Parte 2, 36:05 — mappa Africa occidentale: il nodo centrale «Civiltà dell'Africa occidentale» su due righe esce dal riquadro sopra e sotto.
- [MIGLIORIA, ancora presente] Parte 2, 56:45–57:35 (glossario) — la lista delle parole sulla destra è piccola (circa 22–24 px a 1080p).
- [MIGLIORIA, ancora presente] Parte 1, 25:00 e 51:15 — immagini del docente molto piccole (miniatura di ~100 px in basso a sinistra, striscia di 5 icone illeggibili a 51:15).
- [MIGLIORIA, ancora presente] Parte 1 e 2 — tondo della prof piccolo e grigio, sorgente a bassa risoluzione (viso ora tendenzialmente centrato).
- [MIGLIORIA, dubbio] Parte 2, 59:15 — sigla finale: la scritta «GRAZIE PER L'ATTENZIONE» appare tagliata a destra («…ATTENZION») nel fotogramma (probabile animazione in ingresso).

### Ideazione · Lez. 11 · Il costume medievale · ESITO: MIGLIORIE
Verificato: Vimeo = CFG.dur (3600 s; video ricaricato il 29/12 06:16); soste Q1 11:58, Q2 25:25, VF 58:09 a stop.t e +2 sulle schede blu «Mettiti alla prova» / «Verifica finale» (nessuna risposta); copertina 0:25–0:50 (con e senza docente): nessun segnaposto, nessun nome di file, titolo «Il costume medievale» esatto, figurini in proporzione; finale: ripasso 57:00–57:55, mappa 58:00, verifica 58:10, sigla con diritti 58:18, intro «Per te · Compiti» 58:22, 5 compiti «COMPITO N DI 5» uno alla volta (58:34–59:50), CT.ap = 5, riga «Svolgi i compiti qui sotto e premi Consegna…» a 59:59 (scritta con «alla docente»); 8 fotogrammi sparsi + 3 mirati (26:10–28:05): piè di pagina solo materia + Pagina N, tondo piccolo con fascia gialla, max 3 card, parole chiave ≤5, approfondimenti con immagini grandi (33:00, 42:00, 54:00).
Non verificato: audio (timbro, pause, giunture, voci Kore, voce dei compiti), bordo giallo a 10 punti, immagini deformate (ieri nessuna: non rimisurate; a vista in proporzione), risposte nei quiz oltre le schede titolo.
Difetti:
- Difetto di ieri CHIUSO (era BLOCCANTE): riquadro «SEGNAPOSTO IMG_COPERTINA» sulla copertina (0:35–0:50) — non c'è più; ieri il foglio non allineato al video: questo è il video su Vimeo.
- [MIGLIORIA, ridotto] Parte 1, 27:10–28:05 — la slide «Pagina 41» (3 card) resta ferma almeno 55 s con solo il bordo giallo che cambia (a 26:10 c'è già un'altra slide, Pagina 40); non misurabile se supera i 90 s di Caputi.
- [MIGLIORIA, ancora presente] Parte 1, 49:12 e simili — card con iniziale minuscola e «;» finale («supertunicale, una sopravveste…;», «cipriana, un abito raffinato…»): non sono frasi intere (§4).
- [MIGLIORIA, ancora presente] Parte 1, 7:12 — immagine dell'arazzo di Bayeux piccola in una cornice alta, molto spazio vuoto; a 49:12 miniature di 8 immagini piccole (poco leggibili).
- [MIGLIORIA, dubbio] Parte 1, 24:00 — scheda mappa (solo legenda in alto) quasi vuota nel fotogramma campionato (probabile inizio costruzione).

### Ideazione · Lez. 12 · Il ’400 italiano · ESITO: BLOCCANTE
Verificato: Vimeo = CFG.dur (P1 3008 s, P2 2361 s; video ricaricati il 29/12 00:37, nuovo montaggio con quiz dentro il video); soste P1 Q1 16:35 (Quiz, a +2 s ancora «Quiz»), Q3 48:19, Q2 34:37 e P2 Q4 13:07, VF 32:43 («Verifica di sbarramento») a stop.t e +2 su schede blu giuste; compiti P2: sigla con diritti 37:52, intro «Compiti» 37:57, 5 compiti uno alla volta (38:10–39:10, uguali ai 5 di CT.ap), riga «Svolgi i compiti qui sotto e premi Consegna…» a 39:18; quiz e verifica: 9 quiz + 13 domande di verifica campionati ogni ~15 s: nessuna spunta o evidenziazione durante le domande; le opzioni si accendono una alla volta (la «B» attenuata a inizio domanda è l'animazione d'ingresso, non una risposta); 8+8 fotogrammi sparsi: fondo bianco, piè di pagina solo materia + Pagina N, tondo con fascia gialla, max 3 card.
Non verificato: audio (timbro, pause, giunture, voci Kore, voce dei compiti), bordo giallo a 10 punti, immagini deformate (ieri nessuna: non rimisurate; a vista in proporzione).
Difetti:
- [BLOCCANTE, lieve (≈0,3–0,4 s)] Parte 1, 18:14.5–18:14.9 (fine del quiz 1, ultima domanda: «La melagrana» evidenziata in verde e «✓ Risposta corretta: A» in basso, in dissolvenza verso il nero) e Parte 2, 37:51.2–37:51.5 (ultima domanda della verifica: «Emilio Cavallini» evidenziato e «✓ Risposta corretta: C»): la risposta giusta compare per un istante prima della dissolvenza. Misurato su questi due punti; verosimile su ogni ultima domanda di quiz (Q1–Q5) e della verifica, non controllati uno per uno. Tra una domanda e l'altra (es. 16:55.2→16:55.4) la risposta non compare.
- Difetti di ieri CHIUSI: risposta verde/gialla con «✓ Risposta corretta» per tutta la domanda (P1 e P2 e verifica); card «Le maniche costituiscono…» tagliata a 37:09 (ora intera sopra il piè di pagina).
- [MIGLIORIA, ancora presente] Parte 1, 16:30 (ripasso del 1° argomento) — l'ultima riga «La melagrana è il motivo dominante.» arriva sul piè di pagina «Pagina 20»; altre righe escono dal fondo.
- [MIGLIORIA, ancora presente] Parte 2, 32:05–32:15 («Ripasso finale») — la quarta card «Quarto: calze-brache…» si sovrappone al piè di pagina («Pagina 57») e la quinta esce dallo schermo.
- [MIGLIORIA, ancora presente] Parte 2, 2:55–3:10 — slide «Calze-brache, camicia e farsetto»: la card della berretta di Lorenzo de' Medici arriva sul piè di pagina («Pagina 6»).
- [MIGLIORIA, ancora presente] Parte 2, 36:15–36:36 (verifica, domanda sulla gonnella-sottana) — il titolo di 5 righe si sovrappone alla prima riga di risposte («intercambiabili?» su «Gamurra (o zippa)»).
- [MIGLIORIA, ancora presente] Parte 2, 32:25 («Riepilogo · Le mappe della lezione») — una sola mappa, piccola e illeggibile (miniatura di circa 190 px); le mappe degli altri argomenti non si vedono.

### Ideazione · Lez. 14 · Il '500 italiano · 1 Parte · ESITO: MIGLIORIE
Verificato: Vimeo 1258479616 durata 3330 s = CFG.dur 3330,03 (ricaricato 29/12 06:16). 7 soste (Q1 872,9 · Q2 1159,8 · Q3 1561,7 · Q4 1937,6 · Q5 2877,5 · Q6 3066,5 · VF 3229,1): a stop.t e +2 s tutte sulla scheda blu Quiz (5 domande) o Verifica (8 domande). Dopo ogni sosta (+1, +4, +8 s) nessuna risposta svelata. Difetto di ieri (tondo con dipinto fermo 23:05 e 23:25–23:34): fotogrammi a 1385,8 / 1387 / 1406 / 1410 / 1413 s mostrano il viso della prof nel tondo, nessun dipinto: CHIUSO. Coda: sigla finale con avviso diritti (3235–3237 s), intro «Compiti» (3238–3241 s), 5 compiti uno alla volta (3250–3330 s, coerenti con CT.ap, 5), mappa finale e ripasso prima. 8 fotogrammi sparsi: fondo bianco, piè di pagina solo materia + «Pagina N», fascia gialla, max 3 card, niente segnaposto. Voce a fine video: silenzio da 3328,4 s, nessun taglio brusco.
Non verificato: controllo_rapido.py e foglio completo (non rifatti: controllo leggero da Vimeo); testo letto dalla voce ai compiti; immagini deformate; timbro, labbra, tagli del docente.
Difetti:
- [MIGLIORIA] Parte 1, 55:15–55:30 (3315–3330 s) — ancora assente sullo schermo la riga finale «Svolgi i compiti qui sotto e premi Consegna…»: l'ultimo fotogramma (3329,6 s) mostra il Compito 5 (già segnalato ieri, non chiuso). Non verificabile se la voce la dice.
- [MIGLIORIA] Parte 1, 53:59–54:10 circa (3241–3250 s) — scheda «I compiti della lezione» vuota dopo l'intro per alcuni secondi prima del Compito 1 (non misurato con precisione, sotto i 5 s).
- Difetto di ieri sul tondo: chiuso.

### Ideazione · Lez. 16 · Il Seicento italiano · 1 Parte · ESITO: BLOCCANTE
Verificato: Vimeo 1258438867 durata 3331 s = CFG.dur 3331,07 (ricaricato 29/12 00:40). 11 soste (Q1 361,4 … Q10 3047,4, VF 3239,5): a stop.t e +2 s tutte sulla scheda blu «Quiz» o «Verifica di sbarramento»; dopo ogni sosta (+1, +4, +8 s) nessuna risposta svelata. Difetto di ieri sulla mappa «Influenze europee sul costume italiano» (49:50): fotogrammi 2990–3020 s mostrano la mappa pulita, riquadri Stile spagnolo/francese/olandese con elenchi dentro i box, niente accavallamenti: CHIUSO. Coda: Ripasso finale, mappa finale costruita ramo per ramo, verifica, sigla con diritti (3243,5 s), intro «Compiti», 5 compiti, riga finale «Svolgi i compiti qui sotto e premi Consegna…» a schermo da 3325 s fino all'ultimo fotogramma: presente. 8 fotogrammi sparsi: fondo bianco, piè di pagina materia + «Pagina N».
Non verificato: controllo_rapido.py e foglio; voce dei compiti; immagini deformate; timbro, labbra, tagli del docente.
Difetti:
- [BLOCCANTE] Parte 1, 54:11–55:25 (3251–3321 s) — NON CHIUSO: i 5 compiti letti e mostrati trattano il Cinquecento (corte francese, verdugale, Lanzichenecchi, Carlo V e Filippo II, Elisabetta I), non il Seicento della lezione; identici anche a CT.ap della pagina. Sono parole del docente: serve la decisione della master/Sara (file compiti sbagliato?).
- [MIGLIORIA] Parte 1, 54:03–54:10 (3243–3251 s) — la scheda «Compiti» resta bianca col solo titolo alcuni secondi prima del Compito 1.
- [MIGLIORIA] Parte 1, 2990–3020 s — la mappa «Influenze europee» non ha come titolo la domanda del docente (già segnalato ieri).
### Ideazione · Lez. 17 · Il '600 europeo · 1 Parte · ESITO: MIGLIORIE
Verificato: Vimeo 1258479686 durata 3686 s = CFG.dur 3686,6 (ricaricato 29/12 06:17). 6 soste (Q1 933,1 · Q2 1424,3 · Q3 2152,4 · Q4 2902,3 · Q5 3191,2 · VF 3392,8): a stop.t e +2 s tutte sulla scheda blu Quiz (domanda 1 di 5) o scheda blu della Verifica. Difetto di ieri (risposte svelate nei quiz e nella verifica): fotogrammi a +1, +4, +8 s dopo ogni sosta Q1–Q5, e verifica domande 4, 5, 6, 7 (3486–3576 s): opzioni tutte uguali, nessun verde, nessuna spunta ✓, nessuna «Risposta corretta», nessuna spiegazione: CHIUSO. Coda: sigla finale «Grazie per l'attenzione» con avviso diritti (3583–3585 s), intro «Compiti» (3588–3591 s), i 5 compiti che si accendono uno alla volta (3596–3680 s, uguali a CT.ap, 5), riga finale «Svolgi i compiti qui sotto e premi Consegna…» a schermo da 3680 s fino alla fine; audio presente fino alla fine.
Non verificato: controllo_rapido.py e foglio; le altre migliorie di ieri (card tagliate 46:15 e 47:55, ritratto Hamilton 29:35, schermata ferma 11:05, ripasso finale a miniature, tondo basso) non riguardate; voce letta dei compiti; immagini deformate; timbro, labbra, tagli del docente.
Difetti:
- [MIGLIORIA] Parte 1, 56:32–56:40 (3392,8–~3400 s) — NON CHIUSO: la sosta VF cade su una scheda blu completamente vuota (nessun titolo né testo) per circa 7 s (con audio); la prima domanda compare solo verso 3400 s.
- [MIGLIORIA] Parte 1, 59:16–59:46 (3556 s) — scheda «Verifica finale · domanda 7 di 7» con solo l'etichetta e senza domanda per qualche secondo (transizione).
- [MIGLIORIA] Parte 1, 59:56–61:26 — i compiti sono a testo piccolo (circa 24–28 px a 1080p stimati) sul fondo blu e l'etichetta «COMPITI» è attaccata al bordo alto; leggibili ma sotto i 30 px.
- Difetto di ieri sulle risposte svelate: chiuso.

### Ideazione · Lez. 19 · Il costume extraeuropeo · 1 Parte · ESITO: BLOCCANTE (dubbio di ieri non chiuso: video invariato)
Verificato: Vimeo 1258136766 durata 2968 s = CFG.dur 2968,37. Il video è stato caricato il 27/12 10:27 (prima del 28/12) e ha la stessa durata esatta di quello controllato ieri (2968,37 s): è con ogni probabilità lo stesso video. 4 soste (Q1 893,5 · Q2 1955,0 · Q3 2691,5 · VF 2859,0): a stop.t tutte sulla scheda blu «Quiz · Mettiti alla prova» o «Verifica finale»; a +2 s la scheda sta già sfumando nella successiva (la sosta cade a fine scheda, come ieri). Dopo le soste (+1, +4, +8 s) nessuna risposta svelata. Coda: ripasso finale, mappa finale, sigla con avviso diritti (2868 s), intro «Compiti» (2878 s), 5 compiti uno alla volta (2888–2958 s, uguali a CT.ap, 5), riga finale «Svolgi i compiti qui sotto e premi Consegna…» a schermo da ~2960 s fino all'ultimo fotogramma. 6 fotogrammi sparsi: fondo bianco, piè di pagina materia + «Pagina N», tondo con fascia gialla.
Non verificato: i due inizi del docente a metà frase (0:28 «aver trattato quindi l'evoluzione…» e 0:55 «con quella che è la storia dei popoli islamici»): richiedono ascolto o trascrizione, che qui non ho; controllo_rapido.py e foglio; immagini deformate; timbro, labbra.
Difetti:
- [BLOCCANTE – dubbio, NON chiuso] Parte 1, 0:28 — introduzione della prof che inizia con «aver trattato quindi l'evoluzione…» (frase possibilmente iniziata a metà). Il video non risulta ricaricato dopo il 28/12: da riascoltare.
- [BLOCCANTE – dubbio, NON chiuso] Parte 1, 0:55 — pezzo che inizia con «con quella che è la storia dei popoli islamici»: stessa cosa, da riascoltare.
- [MIGLIORIA] Parte 1, 9:35–10:50 — immagine dei 4 personaggi molto piccola nella slide «La corte imperiale» (non riguardata oggi).

### Ideazione · Lez. 3 · Il costume semitico · 1 Parte · ESITO: MIGLIORIE
Verificato: Vimeo 1258438807 durata 2910 s = CFG.dur 2909,93 (ricaricato 29/12 00:39). 6 soste (Q1 632,6 · Q2 1454,0 · Q3 1861,7 · Q4 2447,3 · Q5 2697,3 · VF 2833,3): a stop.t e +2 s tutte sulla scheda blu «Quiz · Mettiti alla prova» o «Verifica di sbarramento»; dopo (+1, +4, +8 s) nessuna risposta svelata. Difetto di ieri (glossario che esce dal bordo, 45:25–46:15): fotogrammi 2715–2785 s della scheda «Le parole da ricordare» a ogni 10 s: la lista sta dentro lo schermo, righe Abnet, Petigil, Kalathos, Nezem intere e leggibili, nessuna sovrapposizione col piè di pagina, allineamento a sinistra normale: CHIUSO. Coda: ripasso «Argomento per argomento» (card intere, ultima accesa), verifica (2839 s), sigla «Grazie per l'attenzione» con avviso diritti (2845–2849 s), intro «Compiti» (2849 s), 5 compiti (2859–2899 s, uguali a CT.ap, 5), riga finale «Svolgi i compiti qui sotto e premi Consegna…» a schermo da 2903 s fino all'ultimo fotogramma (2909,5 s). Fotogrammi sparsi: fondo bianco, piè di pagina solo materia + «Pagina N», fascia gialla.
Non verificato: controllo_rapido.py e foglio; mappe, glossario nelle altre pagine; immagini deformate; voce dei compiti; timbro, labbra, tagli del docente.
Difetti:
- [MIGLIORIA] Parte 1, 47:25–47:30 (2845–2849 s) — l'avviso dei diritti sta in un riquadro blu piccolo (non bianco 24 px in basso al centro), come ieri (non chiuso).
- [MIGLIORIA] Parte 1, tondo della prof piccolo (circa 140 px) e viso non centrato: non rivisto in dettaglio (ieri già segnalato).
- Difetto di ieri sul glossario: chiuso.

### Ideazione · Lez. 7 · Il costume romano · 1 Parte · ESITO: BLOCCANTE (durata della pagina ≠ Vimeo; il video è a posto)
Verificato: Vimeo 1258479319 ricaricato il 29/12 06:15. 7 soste (Q1 929,7 · Q2 1460,8 · Q3 1810,5 · Q4 2206,8 · Q5 3204,4 · Q6 3525,5 · VF 3682,4): a stop.t e +2 s tutte sulla scheda blu «Quiz · Mettiti alla prova» o «Verifica finale»; dopo (+1, +4, +8 s) nessuna risposta svelata. Difetti di ieri sui compiti (voce troncata dalla fine del video, schermo avanti di un compito, testo del compito precedente sotto il nuovo): fotogrammi 3699–3766 s: intro «Compiti» a 3699 s, poi un compito alla volta in una card sola (C1 3709 s, C2 3719 s, C3 3729 s, C4 3739–3748 s, C5 3750–3758 s), nessun testo accavallato, riga finale «Svolgi i compiti qui sotto e premi Consegna…» da ~3759 s fino all'ultimo fotogramma. L'audio finisce in silenzio (silenzio da 3764,6 s), nessun taglio brusco; i silenzi tra le voci (3746–3747 s, 3758,2–3759 s) coincidono col cambio di card: sincronia plausibile. Il video dura ora 16 s in più (3766 s) rispetto a quello di ieri: compiti sistemati. CHIUSO (voce e schermo coerenti; non ascoltata parola per parola). Sigla finale con avviso diritti a 3690 s. Fotogrammi sparsi: fondo bianco, piè di pagina materia + «Pagina N», tondo con fascia gialla.
Non verificato: controllo_rapido.py e foglio; che la voce dica esattamente i 5 compiti (solo coerenza dei silenzi); le migliorie di ieri (approfondimenti brevi, schermata ferma 54:59, immagini piccole, tondo non centrato, avviso diritti piccolo); immagini deformate; timbro, labbra, tagli del docente.
Difetti:
- [BLOCCANTE] pagina, CFG.dur = 3749,8 s ma il video su Vimeo dura 3766 s (+16,2 s): la pagina non è stata aggiornata dopo il video corretto. Le soste non ne risentono (tutte giuste), ma il cursore e il tempo totale della pagina sono sbagliati (62:29 invece di 62:46). Va aggiornato CFG.dur a 3766 (non toccato qui).
- [MIGLIORIA] Parte 1, 0:00–? — non rivisti gli approfondimenti A1–A3, A9 sotto i 40 s (segnalati ieri).
- Difetti di ieri sui compiti (voce troncata, fuori sincrono, testo accavallato): chiusi.

### Laboratori tecnologici ed esercitazioni · Lez. 11 · Giacche · 1 Parte · ESITO: MIGLIORIE
Verificato: Vimeo 1258439499 durata 3277 s = CFG.dur 3277,17 (ricaricato 29/12 00:45). 9 soste (Q1 402,4 · Q2 748,8 · Q3 1178,4 · Q4 1497,4 · Q5 1859,1 · Q6 2195,5 · Q7 2492,3 · Q8 2949,2 · VF 3102,5): a stop.t e +2 s tutte sulla scheda blu «Mettiti alla prova» (domanda 1 di 5) o «Verifica di sbarramento»; le opzioni compaiono una alla volta, tutte uguali. Difetto di ieri (risposta giusta evidenziata, «✓ Risposta giusta: A» dopo il quiz Q2 e nella verifica): fotogrammi a +1, +4, +8 s di tutte le soste e verifica intera (domande 1–7, 3117–3200 s) a ogni 10 s: nessuna opzione verde o gialla, nessuna spunta, nessuna scritta «Risposta giusta», nessuna spiegazione: CHIUSO. Coda: ripasso della lezione, verifica, sigla «Grazie per l'attenzione» con avviso diritti (3204–3208 s), intro «Compiti» (3210 s), 4 compiti uno alla volta (3217–3270 s, 4 = CT.ap), riga finale «Svolgi i compiti qui sotto e premi Consegna…» («Ora tocca a te») a schermo da ~3271 s fino all'ultimo fotogramma. Fotogrammi sparsi: fondo bianco, tondo con fascia gialla, piè di pagina solo materia + «Pagina N», schede blu a tutto schermo.
Non verificato: controllo_rapido.py e foglio; copertina/titolo; mappe; voce dei compiti; timbro, labbra, tagli del docente; immagini deformate.
Difetti:
- [MIGLIORIA] Parte 1, 52:07 (3127 s, domanda 2 di 7) e 53:17 (3197 s, domanda 7 di 7) — NON CHIUSO: l'opzione B su due righe tocca/sovrappone il riquadro C (linea di contatto).
- [MIGLIORIA] Parte 1, 52:57 (3177 s, domanda 6 di 7) — per un attimo la scheda mostra la domanda senza opzioni (a 3187 s ci sono tutte): comparsa ritardata.
- Difetto di ieri sulle risposte svelate: chiuso.

### Laboratori tecnologici ed esercitazioni · Lez. 15 · Stesura e taglio · 1 Parte · ESITO: OK
Verificato: Vimeo 1258438710 durata 3268 s = CFG.dur 3267,83 (ricaricato 29/12 00:39). 5 soste (Q1 824,6 · Q2 1604,2 · Q3 2227,2 · Q4 2782,9 · VF 2986,1): a stop.t e +2 s tutte sulla scheda blu «Quiz · …» o «Verifica finale». Difetto di ieri (risposta giusta evidenziata in verde, una sola opzione visibile): fotogrammi a +1, +4, +8 s di tutte le soste e verifica intera (12 domande, 3067–3177 s, una ogni 10 s): le opzioni compaiono una alla volta e restano tutte uguali, nessun verde, nessuna spunta, nessuna «risposta corretta», nessuna spiegazione. L'opzione attenuata a inizio domanda è solo la comparsa progressiva (a +4 s ci sono tutte): CHIUSO. Coda: sigla «Grazie per l'attenzione» con avviso diritti (3181 s), intro «Da svolgere · Compiti» (3185 s), 4 compiti uno alla volta (3197–3255 s, 4 = CT.ap), riga finale «Svolgi i compiti qui sotto e premi Consegna…» a schermo da ~3260 s fino all'ultimo fotogramma. Fotogrammi sparsi: schede blu a tutto schermo, piè di pagina materia + «Pagina N».
Non verificato: controllo_rapido.py e foglio; ripasso Tecniche di taglio a 37:00 (card tagliata) e mappe sotto i 34 px (migliorie di ieri, non rivisti); primo fotogramma nero; voce dei compiti; timbro, labbra, tagli del docente; immagini deformate.
Difetti:
- Nessun difetto bloccante né nuovo trovato. Il difetto di ieri (risposte svelate) è chiuso.


Metodo comune (G5): video Vimeo (CFG.vimeo) scaricato a 540p per ogni Parte, analisi locale: durata, LUFS, pause mute >2,5 s (nessuna in nessuna Parte), fotogrammi ogni 2 s, soste a stop.t e +2 s, finestre dei quiz a 4 fotogrammi/s per cercare la risposta evidenziata (anche nelle dissolvenze), ultimi minuti con i compiti. Non verificato in tutto il gruppo: sha256 dei pezzi (per questi tag non c'è ramo revisione: video definitivo = Vimeo), immagini deformate (nessun originale confrontato), tagli a metà frase, voci Kore, sincronia, controllo_rapido.py (non rifatto: ricontrollo leggero). LUFS dei video tra −16,0 e −16,8, nessuna pausa muta sopra 2,5 s.

### Laboratori tecnologici ed esercitazioni · Lez. 16 · Lavorazione · 2 Parti · ESITO: MIGLIORIE
Verificato: durata Vimeo = CFG.dur (P1 3094,02 vs 3094,06; P2 2258,99 vs 2258,93); video creato 29/12. Soste: P1 Q1 14:35, Q2 36:56, Q3 50:36 e P2 Q4 16:30, Q5 30:41, VF 33:50 cadono (t e t+2) sulla scheda blu «Quiz» / «Verifica di sbarramento». Risposte svelate (difetto di ieri P1 15:00, P2 34:28 e 35:28): CHIUSO. Guardate tutte le domande di Q1, Q2, Q3 e Q4/Q5 a finestra continua e le dissolvenze: nessuna opzione verde né «Risposta giusta»; verifica 12 domande senza risposte. Compiti P2: intro, 4 compiti uno alla volta con bordo giallo, riga «Svolgi i compiti qui sotto e premi Consegna…».
Non verificato: sigla finale con diritti (non cercata in P2), immagini deformate, tagli del docente.
Difetti:
- [MIGLIORIA] Parte 2, 36:30–37:38 — nella slide dei compiti il compito 1 («…produzione industriale.») è coperto dalla card 2 e la riga finale «Svolgi i compiti…» a 37:35 si sovrappone al testo del compito 4; l'etichetta «COMPITI» in alto è tagliata dall'intestazione. (Il «dubbio» di ieri è confermato.)
- [MIGLIORIA, dubbio] Parte 1, 13:40 — mappa «La standardizzazione»: la casella «Documentazione tecnica» ha il testo che esce in basso e arriva al piè di pagina («ogni operazione» tagliato); può essere l'animazione in corso, da riguardare a 13:50.
- Difetto di ieri: chiuso sì (risposte). Restano le migliorie delle tavole tagliate non ricontrollate.

### Laboratori tecnologici ed esercitazioni · Lez. 2 · Sartoria · 2 Parti · ESITO: MIGLIORIE
Verificato: durata Vimeo = CFG.dur (P1 2736,26/2736,20; P2 2878,14/2878,16); video creato 29/12. Soste P1 Q1–Q6 (9:29, 14:00, 19:48, 30:37, 36:33, 44:22) e P2 Q7–Q10 + VF (7:09, 18:12, 34:33, 45:12, 46:58) tutte su scheda blu «Quiz» / «Verifica di sbarramento» (a t e t+2). Le schede quiz di questa lezione sono solo il titolo (domande nella pagina): nessuna risposta visibile. Riepilogo P1 ora arriva al «Sesto: gli elementi del capo» (difetto di ieri chiuso); card «Il metraggio delle gonne» a 13:00 ora intera (chiuso); P2: sigla finale con diritti (47:06), intro Compiti, 5 compiti uno alla volta e riga finale (47:22–47:58). Il «dubbio bloccante» di ieri (testo sotto i 30 px nelle card lunghe) non è un bloccante: a 21:51 le card sono di 3–4 righe leggibili.
Non verificato: riepilogo di P2 (45:54–46:07 di ieri), testo in pixel, immagini deformate.
Difetti:
- [MIGLIORIA] Parte 1, 27:30 e 29:28 — card lunghe (6–7 righe di elenco) su una sola slide: troppo testo, corpo vicino ai 30 px.
- Difetto di ieri: chiuso sì (nessun bloccante certo; il dubbio non confermato).

### Laboratori tecnologici ed esercitazioni · Lez. 4 · Pantalone · 2 Parti · ESITO: BLOCCANTE
Verificato: durata P2 ora = pagina (2564,78 vs 2564,73: la MIGLIORIA di ieri è chiusa); P1 2703,15 vs 2703,12. Soste P1 Q1–Q4 (14:31, 25:10, 36:54, 43:22) e P2 Q1–Q4 + VF (7:14, 15:13, 27:25, 40:19, 41:39) su scheda blu «Quiz»/«Verifica finale». Nessuna risposta visibile (le schede quiz sono il solo titolo). P2: sigla finale con diritti (41:50), 4 compiti uno alla volta, riga finale su scheda blu. P1 si chiude con sigla finale con diritti.
Non verificato: immagini deformate; glossario/tagli del docente.
Difetti:
- [BLOCCANTE, non chiuso] Parte 1, 44:50–45:00 — c'è ancora la scheda «Verifica finale» («Rispondi a tutte le domande… almeno l'80%») subito prima della sigla finale, ma CFG.stops di P1 ha solo Q1–Q4: nessuna sosta VF. La scheda promette una verifica che nella pagina non c'è. Va tolta la scheda dal video o aggiunta la verifica.
- [MIGLIORIA] Parte 1, 44:00 — glossario: le card si toccano/si sovrappongono (la seconda attaccata alla prima, «Vestibilità»).
- Difetto di ieri: P1 verifica mancante = NON chiuso; durata P2 = chiuso.

### Laboratori tecnologici ed esercitazioni · Lez. 5 · Industrializzazione · 2 Parti · ESITO: MIGLIORIE
Verificato (pagina `lez5-p1`/`lez5-p2`): durata P2 ora = CFG (1976,32 vs 1976,28): il BLOCCANTE di ieri (−43 s) è CHIUSO; P1 3346,94 vs 3347,00. Soste P1 Q1–Q7 e P2 Q8–Q11 + VF su scheda blu «Mettiti alla prova» (t e t+2) con il sottotitolo dell'argomento giusto; VF su «Verifica di sbarramento» (31:49), poi «Fine della lezione», sigla con diritti (32:08), intro «Compiti», 4 compiti uno alla volta e riga finale (fino a 32:56). Nessuna risposta visibile (schede solo titolo). Sigla finale P1 con diritti (55:45).
Non verificato: mappa finale di P2 (dubbio di ieri), spiegone di P2, immagini deformate.
Difetti:
- [MIGLIORIA] Parte 1, 6:00 — mappa 1: la casella grande «Ciclo industriale» arriva al piè di pagina, testo piccolo (come ieri).
- [MIGLIORIA] Parte 2, 32:05 — scheda «Fine della lezione»: testo e linea gialla fuori allineamento (testo spostato a destra).
- Difetto di ieri: chiuso sì.

### Laboratori tecnologici ed esercitazioni · Lez. 7 · Confezionamento · 2 Parti · ESITO: BLOCCANTE
Verificato: durata Vimeo = CFG.dur (P1 2790,02/2789,97; P2 2964,22/2964,17); soste Q1–Q3 (6:46, 34:12, 45:41) e Q4, Q5, VF (28:42, 43:18, 46:24) su schede quiz/verifica; compiti P2 (4, uno alla volta). A pieno schermo le risposte non si vedono più (nessuna opzione verde per tutta la finestra); la verifica P2 (10 domande) è pulita (guardate le dissolvenze delle domande 1–2).
Non verificato: tutte le dissolvenze delle domande 2–9 della verifica, immagini deformate.
Difetti:
- [BLOCCANTE, residuo] Parte 1, 45:49, 46:07, 46:25 (e dissolvenze ogni ~9 s di Q1 6:58–7:30, Q2 34:20–34:55) e Parte 2, 29:15 e 29:25 (Q4, ultime domande) — nella dissolvenza a nero di ogni domanda (circa 1 s, luminosità ridotta) restano visibili la riga verde della risposta giusta e la scritta «Risposta giusta: A/B». A luminosità piena non compaiono, ma sono leggibili nel fotogramma. Il difetto di ieri non è chiuso del tutto: va tolto lo strato della risposta dal montaggio. Nota: la master può decidere se un residuo di 1 s in dissolvenza è accettabile.
- [MIGLIORIA] Parte 2, 49:20–49:22 — la riga finale dei compiti «Svolgi i compiti qui sotto…» esce dal fondo dello schermo e si sovrappone al piè di pagina; l'ultima card è tagliata.
- [MIGLIORIA] Parte 2, 44:42 — glossario con testo molto piccolo.
- Difetto di ieri: chiuso solo in parte (sì a pieno schermo, no in dissolvenza).

### Laboratori tecnologici ed esercitazioni · Lez. 9 · Sartoria · 1 Parte · ESITO: MIGLIORIE
Verificato: durata Vimeo = CFG.dur (3729,81/3729,77). Soste Q1–Q4 (14:00, 34:39, 44:54, 55:30) su «Mettiti alla prova» con l'argomento giusto, VF (58:34) su «Verifica di sbarramento», 9 domande. I BLOCCANTI di ieri (risposta evidenziata e «Risposta giusta» nei quiz a 14:14, 34:57, 46:00, 56:00 e nella verifica a 59:29/59:44): CHIUSI. I quiz sono ora solo il titolo; nella verifica nessuna opzione evidenziata né nelle dissolvenze. Compiti: intro «Da svolgere / Compiti», 4 compiti con bordo giallo uno alla volta, riga finale evidenziata. 
Non verificato: sigla finale con diritti (non cercata), «Parole chiave» vuote a 20:00, immagini deformate.
Difetti:
- [MIGLIORIA] Parte 1, 58:44 e 60:00 — verifica: le caselle delle opzioni a 3 righe si toccano/sovrappongono (A–C, B–D).
- Difetto di ieri: chiuso sì.

### Letteratura V · Lez. 12 · Narrativa e saggistica del primo Novecento · 1 Parte · ESITO: MIGLIORIE
Verificato: durata Vimeo 3409,51 vs CFG 3409,00 (0,5 s: il BLOCCANTE di ieri, −70 s, è CHIUSO; video creato 29/12). Soste Q1–Q4 (10:15, 18:29, 28:10, 39:23), Q5 (52:02), VF (55:13) ora su scheda blu «Quiz» (titolo argomento giusto) e «Verifica finale»: il difetto di ieri (soste su slide del docente / glossario) è CHIUSO. Compiti: scheda «Gli esercizi da svolgere» con 4 compiti uno alla volta e riga finale, dura 55:26–56:49 (ieri: 2 s): CHIUSO. Sigla finale con diritti a 55:15. Nessuna risposta visibile.
Non verificato: intro «Compiti» di 3,5 s, immagini deformate.
Difetti:
- [MIGLIORIA] Parte 1, 10:17, 18:31, 28:12, 39:25, 52:04 — a t+2 s sulla scheda quiz compare per circa 0,5 s una sovrapposizione di testi («PAUSA DEL VIDEO · QUIZ / Quiz N» sopra il titolo): dissolvenza con residuo di una vecchia scheda.
- [MIGLIORIA] Parte 1 — «Prof. Giorgio Mazzotti» nel piè di pagina delle slide (es. 52:06): difetto non bloccante di ieri, ancora presente.
- [MIGLIORIA] Parte 1, 52:02–52:05 — la scheda Quiz 5 dura 2 s e si dissolve nella mappa (Q5 è l'ultima domanda: sosta ok ma scheda brevissima).
- Difetto di ieri: chiuso sì.

### Letteratura V · Lez. 13 · Italo Svevo · 2 Parti · ESITO: MIGLIORIE
Verificato: durata Vimeo = CFG.dur (P1 2961,92/2961,90, video del 6/12 senza modifiche di contenuto ma ok; P2 3358,76/3359,00). Soste P1 Q1 (27:07), Q2 (39:54), Q3 (49:15) e P2 Q4 (51:18), VF (54:21) sulle schede blu giuste. Compiti P2: il BLOCCANTE di ieri (compiti assenti) è CHIUSO: «I compiti della lezione», 4 compiti con «Compito N di 4» uno alla volta e riga finale «Svolgi i compiti qui sotto e premi Consegna…» (54:36–55:58). P1 si chiude con sigla finale e diritti (49:21).
Non verificato: intro «Compiti» di 3,5 s e sigla finale di P2 (non cercate), immagini deformate.
Difetti:
- [MIGLIORIA] Parte 2, 51:20 — nel piè di pagina della mappa si legge «LETTERATURA ITALIANA V · Pr…» (probabile nome del docente tagliato).
- [MIGLIORIA] Parte 2, 54:21 — scheda «Italo Svevo» della verifica: pillola gialla in alto minuscola e illeggibile, e pillola ripetuta più in basso.
- Difetto di ieri: chiuso sì.

## G6 · Letteratura V · ricontrollo leggero (video Vimeo della pagina, 29/12)
Metodo: fotogrammi a stop.t, +2, +5 di ogni sosta, 8 fotogrammi sparsi, ultimi 4 minuti ogni 10 s, fotogrammi extra sui punti del difetto, silencedetect (−45 dB, ≥2 s) sulle sole finestre del difetto. Video non scaricati interi: controllo_rapido.py NON lanciato (brief3). Durate: Vimeo = CFG.dur in tutte le Parti (vimeo74.json). Nessuna risposta svelata su nessuna scheda Quiz/Verifica campionata.

### Letteratura V · Lez. 14 · Luigi Pirandello · 2 Parti · ESITO: MIGLIORIE
Verificato: difetto di ieri CHIUSO (P2 mappa). P2 41:30–43:34: mappa ridisegnata, fondo bianco, riquadri pastello BES con bordo pieno, legenda grande in alto a destra, titolo-domanda «Che cosa sappiamo di Luigi Pirandello: la vita, le tematiche e le opere?», costruzione ramo per ramo con riquadro giallo (11 fotogrammi), mappa d'insieme ferma 4,4 s (silencedetect 2609,9–2614,3). Compiti P2: intro «I compiti della lezione», 4 compiti con bordo giallo, riga finale «Svolgi i compiti qui sotto e premi Consegna…» (2822–2827); CT.ap=4 coerente; nessuna pausa muta oltre 4,4 s. Durata P1 2745 / P2 2827 = pagina. Soste P1 (Q1–Q4) e P2 (Q1–Q6 + VF) a stop.t sulla scheda Quiz/Verifica col titolo giusto. P1 Vimeo creato il 06/12: non toccato (ieri solo MIGLIORIE).
Non verificato: tagli a metà frase, sincrono, voci Kore, timbro, spiegone di apertura P2 (0:20–1:30 non campionato), controllo_rapido, deformazione immagini (webcam 4:3 a occhio: 1,34, ok).
Difetti:
- [MIGLIORIA] P2 43:34 — mappa d'insieme parziale: non entra a 34 px, mostra centro, rami e riquadri di secondo livello (limite dichiarato dalla chat). Titolo-domanda scritto dalla chat: da confermare.
- [MIGLIORIA] P2 45:17–45:27 — scheda «FINE» in serif non del kit; niente sigla finale con avviso dei diritti (dopo la Verifica c'è subito «I compiti»).
- [MIGLIORIA] P2 45:26 (stop VF 45:26) — etichette «VERIFICA FINALE» e «10 domande · per continuare…» in carattere a spaziatura fissa; pausa muta 4,2 s sulla scheda VF (2723,4–2727,6).
- [MIGLIORIA] P1 e P2 (parti vecchie) — «Prof. Giorgio Mazzotti» nel piè di pagina; a +2 s da ogni sosta quiz doppia scritta a fantasma (dissolvenza); P1 slide uguali per 4–6 min e titoli incoerenti (di ieri, non toccati).

### Letteratura V · Lez. 16 · Umberto Saba · ESITO: MIGLIORIE
Verificato: difetto di ieri CHIUSO (compiti senza voce, 94,6 s muti). Dopo la sigla finale con avviso dei diritti (53:26) c'è l'intro «Per la prossima volta · Compiti» (3209–3212), i 4 compiti con bordo giallo e la riga finale «Svolgi i compiti qui sotto…» (3300–3305). Audio presente: silencedetect 3195–3306 solo 3 pause da 2,3–2,5 s. CT.ap=7 in pagina (conteggio parole dello script): i 4 compiti mostrati; da riconfrontare con compiti.json della master. Durata 3306 = pagina. Soste Q1–Q4 + VF (53:21) su schede corrette. Mappa BES con legenda, glossario presente (3116).
Non verificato: tagli a metà frase, sincrono, voci Kore, controllo_rapido, deformazione (ritratto di Saba non campionato).
Difetti:
- [MIGLIORIA] P1 49:21–51:55 — mappa ancora spezzata in «Mappa · 1 di 2» e «2 di 2» (deve essere unica); titolo non è la domanda del docente.
- [MIGLIORIA] P1 — pillole di ripasso su fondo bianco (14:55, 26:23; di ieri, non toccate).

### Letteratura V · Lez. 18 · Eugenio Montale · ESITO: MIGLIORIE
Verificato: difetto di ieri CHIUSO (compiti). Sigla finale con avviso diritti (49:42–49:46), intro «Per la prossima volta · Compiti», 4 compiti con bordo giallo, riga finale presente (3062–3069,5); audio senza pause oltre 2,4 s sulla finestra 2970–3070. Durata 3070 = pagina. Soste Q1–Q6 + VF su schede corrette.
Non verificato: tagli a metà frase, sincrono, voci Kore, controllo_rapido, deformazione.
Difetti:
- [MIGLIORIA] P1 45:36 — mappa ancora divisa in 3 schermate («MAPPA 1 DI 3»); titolo non è la domanda.
- [MIGLIORIA] P1 49:36 (stop VF) — la scheda «Verifica finale» ha una fascia sottile giallo-blu in alto e in basso; a +2 s dai quiz doppia esposizione dei titoli (7:11, 13:33, 28:59, …).

### Letteratura V · Lez. 19 · Dal secondo dopoguerra a oggi · ESITO: MIGLIORIE
Verificato: difetto di ieri CHIUSO (compiti). Sigla finale con avviso (50:09–50:14), intro «Compiti», 4 compiti letti uno alla volta, riga finale (3088–3094). Pausa muta max 2,4 s (silencedetect 2990–3095). Durata 3095 = pagina. Soste Q1–Q3 + VF corrette; mappa BES con legenda costruita ramo per ramo.
Non verificato: tagli a metà frase, sincrono, voci Kore, controllo_rapido, deformazione.
Difetti:
- [MIGLIORIA] P1 47:59–48:04,5 — scheda bianca vuota (solo titolo e legenda) di circa 5,5 s dopo il quiz 3, all'inizio della mappa; l'audio c'è (nessun silenzio oltre 2 s). Difetto di ieri non toccato.
- [MIGLIORIA] P1 48:40 — scritte della mappa piccole (~28–30 px a 1080p, stima); titolo non è la domanda.
- [MIGLIORIA] P1 50:04–50:06 — la scheda «Fine della lezione · Grazie per l'attenzione» (kit-diversa) precede la sigla finale.

### Letteratura V · Lez. 20 · Carlo Emilio Gadda · ESITO: MIGLIORIE
Verificato: difetto di ieri CHIUSO (compiti). Sigla finale con avviso (47:30–47:33), intro «Per la prossima volta · Compiti», 4 compiti, riga finale (2910–2915,5). Nessuna pausa oltre 2,4 s sulla finestra 2840–2917. Durata 2916 = pagina. Soste Q1–Q6 + VF su schede corrette; mappa BES con legenda costruita ramo per ramo.
Non verificato: tagli a metà frase, sincrono, voci Kore, controllo_rapido, deformazione.
Difetti:
- [MIGLIORIA] P1 tutta la parte vecchia (fino a 47:26) — «Prof. Giorgio Mazzotti» nel piè di pagina, anche sulla scheda VF; coda nuova senza nome.
- [MIGLIORIA] P1 10:28, 20:22, … — doppia esposizione dei titoli a +2 s dalle soste quiz, dissolvenza grigia (di ieri).

### Letteratura V · Lez. 23 · Primo Levi · ESITO: MIGLIORIE
Verificato: difetto di ieri CHIUSO. Le 4 pause delle mappe ora 4,3 / 4,0 / 4,0 / 4,0 s (silencedetect 2740–2900: 2751,4; 2793,9; 2833,2; 2880,2) invece di 6,0/6,0/5,4/5,3. Coda rifatta: sigla finale con avviso (49:51), intro «Compiti», 4 compiti, riga finale (3001–3060,5). Durata 3061 = pagina; VF stop 2986,03 sulla scheda «Verifica finale». Soste Q1–Q4 + VF corrette.
Non verificato: tagli a metà frase, sincrono, voci Kore, controllo_rapido, deformazione.
Difetti:
- [MIGLIORIA] P1 49:46–49:51 — pausa muta 4,9 s sulla sigla finale (2986,4–2991,3), vicina al limite dei 5 s.
- [MIGLIORIA] P1 45:08, 30:41… — quiz con fasce blu e carattere a spaziatura fissa (+2 s), doppia scritta; piè di pagina con «Prof. Giorgio Mazzotti» (di ieri, non toccati); mappe in fila dopo il quiz 4, senza mappa finale unica.

### Letteratura V · Lez. 25 · Pier Paolo Pasolini · ESITO: MIGLIORIE
Verificato: difetto di ieri CHIUSO (60,7 s muti sui compiti). Dopo la VF (38:30) sigla finale con avviso (38:32–38:37), intro «Per la prossima volta · Compiti», 4 compiti con bordo giallo, riga finale (2318–2376,5). silencedetect 2300–2378: solo 2 pause da 2,3 s. Durata 2378 = pagina. Soste Q1–Q6 + VF corrette.
Non verificato: tagli a metà frase, sincrono, voci Kore, controllo_rapido, deformazione.
Difetti:
- [MIGLIORIA] P1 35:30 — mappa con riquadri densi e scritte piccole (stima 22–26 px); titolo «MAPPA DEL PROFESSORE» non è la domanda.
- [MIGLIORIA] P1 6:54, 10:41, 17:16, 24:21, 30:14, 34:31 — doppia scritta a fantasma dopo i quiz; a 34:31 la mappa si sovrappone al quiz 6.

### Letteratura V · Lez. 5 · Giovanni Verga · ESITO: BLOCCANTE
Verificato: durata 3560 = pagina. Difetto di ieri (pagine antologiche illeggibili) CHIUSO nel corpo del testo: T3, T8, T12, T10 hanno ora testo di pagina a passo di riga ~40–42 px, nella card, senza ultima riga tagliata (3 pagine guardate a 1280 px: 1582, 2752, 3164). Soste Q1–Q5 + VF (3543) su schede corrette; sigla finale con avviso (3548–3550).
Non verificato: tagli a metà frase, sincrono, voci Kore, controllo_rapido, deformazione, le 61 scene una per una (guardate 10).
Difetti:
- [BLOCCANTE] P1 59:13–59:20 — i compiti non sono nel video: dopo la sigla c'è solo la scheda «Compiti — Svolgi gli esercizi della lezione e consegnali» fino alla fine (3553–3559,5); i 4 compiti della pagina (CT.ap=4) non sono mostrati né letti, manca la riga «Svolgi i compiti qui sotto e premi Consegna…». Difetto di ieri (classificato MIGLIORIA da A) NON corretto; per il §12 «compiti mancanti» è bloccante.
- [MIGLIORIA, da decidere alla master] P1 19:58, 27:45, 41:04, 42:38, 44:21, 46:00, 48:41, 51:41 (tempi circa) — le intestazioni dell'editore («Temi principali», note e introduzioni) restano a corpo piccolo, stima 21–28 px a 1080p, sotto i 30 px (limite dichiarato dalla chat). Non misurate con precisione.
- [MIGLIORIA] P1 28:25, 33:22, 55:37 — schede «Schema di ripasso» bianche e mappa compressa (di ieri, non toccate).

### Letteratura V · Lez. 7 · Il romanzo nell'Europa e nell'Italia del Decadentismo · ESITO: MIGLIORIE
Verificato: video Vimeo 1258421782 (creato 28/12 22:27, dopo il controllo di ieri), durata 3073 s = CFG.dur 3073. Soste Q1 9:42, Q2 19:07, Q3 36:59, Q4 46:43, VF 49:57: a t tutte sulla scheda Quiz giusta (VF su «Verifica finale», 10 domande, 80%); a t+2 dissolvenza verso la scheda «Pausa del video · Quiz N» (titoli accavallati per ~2 s, solo estetico). Nessuna risposta svelata sulle schede. Coda: «Verifica finale» 49:57 → sigla «GRAZIE PER L'ATTENZIONE» con avviso diritti 50:02 → intro «Compiti» 50:05 → Compiti del docente (1/2) con Compito 1 e 2 (50:12–50:22), (2/2) con Compito 3 e 4 (50:32–50:55), poi riga «Consegna: Svolgi i compiti qui sotto e premi Consegna…» (51:02–51:10); 4 compiti = CT.ap della pagina (4). silencedetect sugli ultimi 113 s (da 49:20): nessuna pausa oltre 2,5 s, quindi i compiti hanno la voce. Fotogrammi sparsi (0:30, 1:00, 7:29, 18:11, 28:53, 31:02, 35:19, 46:01): fondo bianco, piè «LETTERATURA ITALIANA V · Pagina N» senza Prof., nome docente solo nella fascia gialla, nessun riquadro docente a 0:30 (compare a 1:00).
Difetto di ieri (BLOCCANTE: compiti muti 73 s, sigla e intro Compiti mancanti): CHIUSO.
Non verificato: controllo_rapido completo, tagli a metà frase, sincrono, timbro, pronunce, immagini deformate (lezione senza immagini a schermo intero nei fotogrammi guardati).
Difetti:
- [MIGLIORIA] 31:02 — scheda con solo titolo «Il tema del doppio nel Ritratto di Dorian Gray (1/2)» e corpo vuoto (già segnalata ieri; probabile attacco animazione, ancora presente a 31:02).
- [MIGLIORIA] 7:29, 18:11, 28:53, 35:19, 46:01 — schede bianche senza docente con 1–2 card e grande vuoto sotto (come ieri).
- [MIGLIORIA] 0:20–1:04 — titolo di copertina tutto maiuscolo (come ieri; da confrontare col titolo della pagina).
- [MIGLIORIA] t+2 di ogni sosta — titoli accavallati nella dissolvenza verso «Pausa del video».
### Letteratura V · Lez. 8 · Gabriele d'Annunzio · 2 Parti · ESITO: BLOCCANTE
Verificato: P1 video 1252913633 (creato 5/12, non rifatto ieri) durata 2337 = CFG.dur 2336,6; P2 video 1258478381 (creato 29/12 06:08) durata 2083 = CFG.dur 2083. Soste P1: Q1 24:40, Q2 38:48 sulla scheda Quiz giusta; P2: Q3 12:17, Q4 27:24, Q5 30:18, VF 34:13 sulla scheda Quiz giusta / «Verifica finale»; a t+2 solo dissolvenza verso «Pausa del video». Nessuna risposta svelata sulle schede. P1 chiude con sigla «GRAZIE PER L'ATTENZIONE» (38:53). Fotogrammi P1 (0:30, 5:00, 16:40, 30:00) e P2 (0:20, 10:00, 16:40): fondo bianco, piè «LETTERATURA ITALIANA V · Pagina N», nome nella fascia gialla, nessun riquadro docente a 0:20/0:30.
Difetto di ieri P2 (pagine antologiche T6/T7 illegibili 15:11–23:51): CHIUSO. Le pagine sono ora testo vero, grande e leggibile (15:11, 16:37, 18:04, 20:58, 22:25, 23:51); 22:25 mostra due pagine sovrapposte per una dissolvenza.
Difetto di ieri P2 (compiti non visibili nel video): ANCORA PRESENTE. Dopo la verifica: «Fine della lezione», sigla (34:27–34:31, avviso diritti non visibile nei fotogrammi 34:27/34:30/34:31), intro «Compiti» (34:33), poi una scheda bianca «Compiti · Rispondi e premi «Consegna»» ferma 34:37–34:43 (fine video). I 6 compiti della pagina (CT.ap = 6) non compaiono mai né uno alla volta né con bordo giallo; manca la riga «Svolgi i compiti…». silencedetect sugli ultimi 103 s: nessuna pausa oltre 2,5 s (c'è audio, ma sullo schermo non ci sono compiti; non so cosa dica la voce).
Non verificato: controllo_rapido completo, tagli a metà frase, sincrono, timbro, pronunce, mappe (Parte 2 mappa in 3 pezzi: non riguardata), immagini deformate (la fotografia di d'Annunzio non campionata), approfondimenti animati.
Difetti:
- [BLOCCANTE] P2 34:37–34:43 — compiti del docente (6 nella pagina) assenti dal video: solo scheda bianca «Compiti / Rispondi e premi Consegna».
- [MIGLIORIA] P2 34:27–34:33 — sigla finale senza avviso dei diritti visibile; scheda Compiti finale bianca invece di blu scuro.
- [MIGLIORIA] P2 34:18 — dissolvenza «Verifica finale» → «Fine della lezione» passa da una scheda grigio chiaro (lampo chiaro).
- [MIGLIORIA] P1 (invariata, video del 5/12) — schermate lunghe con una sola card (4:03–9:30 ecc.) e foto di d'Annunzio piccola: come ieri, non rivisti.
### Letteratura V · Lez. 9 · Giovanni Pascoli · 2 Parti · ESITO: BLOCCANTE
Verificato: video Vimeo P1 1258478716 (creato 29/12 06:11) durata 3201 = CFG.dur 3201; P2 1258478781 durata 3349 = CFG.dur 3349. Soste P1: Q1 17:41, Q2 23:00, Q3 42:54, Q4 50:11 tutte sulla scheda Quiz giusta; P2: Q1 19:29 (X Agosto), Q2 33:33, Q3 48:30, Q4 54:19, VF 55:32 su «Verifica finale»; nessuna risposta svelata. P1 ora ha solo Q1–Q4 e nessuna scheda «Verifica finale»: chiude con «Ricapitoliamo la Parte 1» (52:45–53:10) e sigla (53:19). P2 si apre con spiegone «Ripasso della Parte 1» (0:20) e mappa unica del docente costruita (3:44, 4:20) con legenda a 5 colori. Fotogrammi guardati: fondo bianco, piè senza Prof., nome nella fascia gialla, nessun riquadro docente a 0:30 (P1).
Difetti di ieri CHIUSI: (a) ripassi P2 con contenuto e intestazione di altri argomenti: ora «Ripasso · X Agosto» 19:20, «L'assiuolo e Temporale» 33:05, «Novembre, Il lampo e Il gelsomino notturno» 48:00, «I Poemetti e le ultime raccolte» 53:56, con contenuti coerenti; (b) scheda «Verifica finale» senza test in P1: tolta; (c) testo piccolo nelle slide a 3 card P1 (23:24, 32:19, 51:08): ora leggibile, circa 35 px a 1080p stimati; pagina «Il gelsomino notturno» P2 40:46 leggibile (stima ~25–30 px, al limite, non misurata); (d) pause mute oltre 5 s sulle mappe: ora 3,9–4,0 s (silencedetect P1: 50:11, 51:07, 51:34, 52:03; P2 spiegone 3:45, 4:12, 4:41).
Difetto di ieri NON CHIUSO: compiti P2. Dopo la verifica: sigla con avviso diritti (55:38), «Ora tocca a te» (55:41), scheda «Compiti · Svolgi gli esercizi della lezione e consegnali» (55:44–55:49, fine). I 4 compiti della pagina (CT.ap = 4) non compaiono sullo schermo né uno alla volta né con bordo giallo; manca «Svolgi i compiti qui sotto e premi Consegna…».
Non verificato: controllo_rapido completo, tagli a metà frase, sincrono, timbro, pronunce, immagini deformate (striscia «X Agosto» di ieri non riguardata), misura esatta dei px del testo, P2 compiti letti dalla voce (silencedetect: ultimi 4,5 s di P2 muti, 55:44–55:49).
Difetti:
- [BLOCCANTE] P2 55:44–55:49 — compiti del docente assenti dal video (solo scheda generica «Compiti»); ultimi 4,5 s muti.
- [MIGLIORIA] P1 50:11, 51:07, 51:34, 52:03 e P2 3:45, 4:12, 4:41 — pause mute di 3,9–4,0 s sulle mappe (sotto 5 s, ma oltre 2,5).
- [MIGLIORIA] P2 54:19, 55:32, 55:40, 55:44 — pause mute 3,0–4,5 s su schede quiz/«Ora tocca a te»/«Compiti».
### Psicologia I-II · Lez. 2 · La psicologia: nascita e sviluppi · 2 Parti · ESITO: MIGLIORIE
Verificato: Vimeo P1 1258439580 durata 3180 = CFG.dur 3180; P2 1258439662 durata 1965 = CFG.dur 1965 (creati 29/12 00:46, dopo il controllo di ieri). Soste P1: Q1 8:15 e Q6 52:57 (prima e ultima) sulla scheda «Quiz» giusta, t+2 stessa scheda; P2: Q7 9:41 «Quiz · Comportamentismo e cognitivismo», VF 31:07 «Verifica finale» (10 domande, 8 su 10); nessuna risposta svelata. Fotogrammi sparsi P1 (0:25, 0:40, 7:22, 25:00, 36:40, 40:41, 52:30, 52:50) e P2 (10:00 a 1280 px, 21:40): fondo bianco/blu scuro, piè «PSICOLOGIA · Pagina N», nome docente solo nella fascia gialla, nessun riquadro docente a 0:25 ma a 0:40 sì; mappe con legenda a 5 colori.
Difetto di ieri (BLOCCANTE, P2 0:20–1:30 spiegone con titoli e sottotitoli sovrapposti): CHIUSO. Ai minuti 0:20, 0:30, 0:40, 0:45, 0:55, 1:10, 1:30 ogni scheda ha un solo titolo e un sottotitolo leggibili («Che cos'è la mente», «Le origini filosofiche», «Il cervello e Phineas Gage», «La psicologia scientifica», «Le prime scuole di pensiero») con la mappa accanto; nessuna sovrapposizione.
Coda P2: VF 31:07 → scheda blu vuota 31:20 → Compiti 1–4 uno alla volta con bordo giallo (31:35–32:38) → riga «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti» (32:44); 4 compiti = CT.ap 4. silencedetect da 31:00: solo due pause di 2,9 e 3,1 s attorno alla Verifica finale (31:03 e 31:08), poi voce fino alla fine.
Non verificato: controllo_rapido completo, tagli a metà frase, sincrono, timbro, pronunce, deformazione immagini (le mappe sono vettoriali), sigla finale (non vista, vedi sotto).
Difetti:
- [MIGLIORIA] P2 31:08–32:44 — dopo la Verifica non si vedono la sigla finale con avviso diritti né l'intro «Compiti» con jingle: si passa a una scheda blu vuota e ai compiti (come ieri).
- [MIGLIORIA] P2 31:35–32:44 — testo dei compiti piccolo (stima 24–28 px a 1080p, al limite).
- [MIGLIORIA] P2 23:03 e 31:03–31:10 — pause mute di 2,9–3,1 s.
- [MIGLIORIA] P1/P2 — pause mute sulle mappe e sui quiz (2,7–4,8 s) e card sola oltre 60 s: non rimisurate, come ieri.
### Psicologia I-II · Lez. 3 · La percezione: la mente e la realtà · ESITO: OK
Verificato: Vimeo 1258438271 (creato 29/12 00:34), durata 3334 = CFG.dur 3334. Tutte le 8 soste sulla scheda giusta: Q1 8:00, Q2 13:22, Q3 18:42, Q4 24:31, Q5 35:34, Q6 42:25, Q7 47:46 su «Pausa del video · Quiz N» col titolo dell'argomento; VF 54:14 su «Verifica finale · La percezione: la mente e la realtà» (10 domande, 80%); a t+2 stessa scheda in dissolvenza; nessuna risposta svelata. Coda: sigla «GRAZIE PER L'ATTENZIONE» con avviso diritti (54:17–54:21), intro «Compiti» (54:22), Compito 1, 2, 3, 4 uno alla volta con bordo giallo (54:28–55:26), riga finale «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti» (55:31–55:33); 4 compiti = CT.ap 4. silencedetect ultimi 104 s: nessuna pausa oltre 2,5 s. Fotogrammi a 3:28, 10:25, 19:40, 35:53, 49:46, 52:05: card con testo grande (circa 38–40 px a 1080p stimati, misurato sul fotogramma a 960 px di larghezza), niente più strisce con metà schermo vuoto; fondo bianco, piè «Psicologia · Pagina N», nome docente solo nella fascia gialla, viso centrato; ripasso finale e «Ricapitolando» in blu / bianco con testo leggibile. Copertina 0:25 senza riquadro docente, titolo esatto.
Difetto di ieri (BLOCCANTE, testo delle card minuscolo in tutte le slide e nei ripassi): CHIUSO. Chiusi anche: sigla finale con avviso diritti (era MIGLIORIA).
Non verificato: controllo_rapido completo, tagli a metà frase, sincrono, timbro, pronunce, immagini deformate (vaso di Rubin, Müller-Lyer non riguardati), glossario, mappe (la lezione non ne ha), tratti fermi oltre 60 s (non rimisurati).
Difetti:
- [MIGLIORIA] 8:02, 13:24, 24:33 — a t+2 delle soste la scheda in dissolvenza verso «Pausa del video» (solo estetico, già visto ieri).
### Scienze umane III-V · Lez. 14 · L'industria culturale e la comunicazione di massa · ESITO: MIGLIORIE
Verificato: Vimeo 1258439259 (creato 29/12 00:43), durata 2585 = CFG.dur 2585. Soste Q1 6:37, Q2 16:50, Q3 30:04, Q4 39:19 sulla scheda «QUIZ · Argomento N» col titolo giusto; VF 41:52 su «VERIFICA FINALE» (10 domande, 80%); a t+2 dissolvenza verso la scheda seguente; nessuna risposta svelata. silencedetect su tutta la Parte (soglia 2,5 s): 5 pause, tutte sotto 5 s: 5:59 (3,7 s, mappa), 15:58 (3,9 s), 29:25 (3,6 s, mappa), 38:42 (4,6 s), 41:49 (4,9 s, scheda Verifica). Coda: Verifica 41:52 → sigla nera con avviso diritti (42:00) → intro «Compiti» (42:07) → scheda «Compiti» con i 4 compiti e riga finale «Svolgi i compiti qui sotto e premi Consegna…» (42:15–43:03, video 43:05); 4 compiti = CT.ap 4. Fotogrammi sparsi (0:25, 0:40, 5:59, 6:00, 23:20): fondo bianco, piè «SCIENZE UMANE · Pagina N», nome docente solo nella fascia gialla, nessun riquadro docente a 0:25 (compare a 0:40), mappa «Che cos'è l'industria culturale?» con legenda a 5 colori, max 3 card.
Difetti di ieri CHIUSI: pause mute oltre 5 s sulle mappe (6:00 e 29:28: ora 3,7 e 3,6 s); mancanza di sigla finale con avviso diritti e di intro «Compiti».
Non verificato: controllo_rapido completo, tagli a metà frase, sincrono, timbro, pronunce, immagini deformate (lezione quasi senza immagini; non misurate), mappe degli argomenti 2 e 4 (come ieri, assunte non fatte dal docente).
Difetti:
- [MIGLIORIA] 42:15–43:03 — i 4 compiti sono tutti insieme su una sola scheda (non uno alla volta col bordo giallo), testo piccolo (stima ~28 px a 1080p), scheda ferma ~50 s.
- [MIGLIORIA] 15:58, 38:42, 41:49 — pause mute di 3,9–4,9 s su ripassi, glossario e scheda Verifica.
- [MIGLIORIA] 6:39, 16:52, 39:21 — a t+2 le soste mostrano già la scheda seguente (nessun problema di risposte).
### Scienze umane III-V · Lez. 17 · La società globale e il suo futuro · ESITO: MIGLIORIE
Verificato: Vimeo 1258479777 (creato 29/12 06:18), durata 2396 = CFG.dur 2396. Soste Q1 6:58, Q2 12:35, Q3 18:48, Q4 26:55, Q5 35:28 su «Pausa del video · Quiz N» col titolo dell'argomento; VF 37:55 su «Verifica finale · La società globale e il suo futuro» (10 domande, 80%); a t+2 stessa scheda; nessuna risposta svelata. silencedetect su tutta la Parte (soglia 2,5 s): nessuna pausa. Volume −16,0 LUFS, LRA 5,1 (ebur128 sul rendition 720p di Vimeo).
Difetti di ieri CHIUSI: compiti (BLOCCANTE, sullo schermo solo «Compito 4» per 90 s) e mancanza di sigla finale/intro Compiti. Ora «Compiti del docente» (38:05), poi «Svolgi i compiti qui sotto» con Compito 1 (38:12–38:32), Compito 2 (38:40–38:50), Compito 3 (39:05–39:20), Compito 4 (39:35–39:55), uno alla volta col bordo giallo; 4 compiti = CT.ap 4. Coda: Verifica finale 37:57 → sigla «GRAZIE PER L'ATTENZIONE» con avviso diritti (37:59–38:03) → intro «Compiti» 38:05 → compiti. Fotogrammi 0:25, 0:40, 1:40: nessun riquadro docente a 0:25 (compare a 0:40), «Gli argomenti di oggi» con tutti e 5 gli argomenti (anche il 3: difetto di ieri a 1:30 risolto); piè «SCIENZE UMANE · Pagina N», nome docente solo nella fascia gialla.
Non verificato: controllo_rapido completo, tagli a metà frase, sincrono, timbro, pronunce, immagini deformate (non campionate), mappa a fine costruzione, ripasso finale argomento per argomento, se la voce legge i compiti 1–3 (l'audio c'è, nessuna pausa).
Difetti:
- [MIGLIORIA] picco audio −0,5 dBFS (misurato sul rendition 720p; limite −1 dBTP): come ieri, non corretto.
- [MIGLIORIA] 38:12–39:55 — schede compiti bianche con testo piccolo (stima ~26 px a 1080p) e metà schermo vuoto.
### Storia III · Lez. 20 · L'assolutismo in Europa · 2 Parti · ESITO: MIGLIORIE
Verificato: Vimeo P1 1254663047 (creato 11/12, non rifatto) durata 3479 = CFG.dur 3478,87; P2 1258460619 (creato 29/12 03:33) durata 1785 = CFG.dur 1785 (ieri il video P2 durava 1927 s: è un altro montaggio). Soste P1 Q1 15:13, Q2 33:05, Q3 46:55, Q4 56:55 sulla scheda QUIZ giusta; P2 Q5 12:54, Q6 25:23 sulla scheda QUIZ giusta e VF 28:21 su «Verifica di sbarramento · Domanda 1 di 10». silencedetect sulle due Parti intere (soglia 2,5 s): nessuna pausa.
Difetto di ieri (BLOCCANTE, P2 28:46: nella verifica la risposta esatta «Thomas Hobbes» in verde con spunta e «giusta», domanda 2): CHIUSO. Nel video P2 ora la verifica mostra solo la domanda 1 con le quattro opzioni A–D tutte uguali, senza evidenziazione, a 28:21, 28:23, 28:26; poi sigla finale (28:30–28:35) e compiti. La domanda 2 e le altre non compaiono più nel video.
Coda P2: sigla «GRAZIE PER L'ATTENZIONE» (28:35) → Compiti 1, 2, 3, 4 uno alla volta con bordo giallo (28:40–29:32), riga finale «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti» (29:38–29:44); 4 compiti = CT.ap 4 (compiti letti? l'audio non ha pause oltre 2,5 s). Spiegone P2 a 1:00 («Ripasso · Parte precedente · Che cosa abbiamo visto finora», immagine di Luigi XIV nitida); 0:20 scheda blu senza testo (attacco dell'animazione).
Non verificato: controllo_rapido completo, tagli a metà frase, sincrono, timbro, pronunce, deformazione immagini (ritratto di Luigi XIV nello spiegone a occhio normale, non misurato), mappe (non viste), avviso diritti sulla sigla finale (nei fotogrammi 28:30 e 28:35 solo logo e titolo).
Difetti:
- [MIGLIORIA] P1 56:55–57:58 — la scheda QUIZ dell'argomento 4 resta ferma 63 s in coda alla Parte; nessuna scheda «La lezione continua nella Parte 2» (invariato rispetto a ieri; il video P1 è quello dell'11/12).
- [MIGLIORIA] P2 28:30–28:35 — avviso diritti non visibile nella sigla finale.
- [MIGLIORIA] P2 29:44 — compiti su 4 card a testo piccolo (stima ~26–28 px a 1080p), nel terzo superiore dello schermo.
- [MIGLIORIA] P1 invariato — nessuna mappa vista; una card sola oltre 2 min (10:52–13:17): non riverificati.

## Gruppo G8 · ricontrollo leggero (Storia III lez. 4, 9 · Storia V lez. 5, 6, 7, 9, 18, 21; lez. 4 saltata: già nel Blocco 1)
Metodo comune: video guardato su Vimeo (CFG.vimeo, 720p, lettura a range). Durata Vimeo = CFG.dur in tutte le Parti (vimeo74.json, tolleranza 2 s). Soste: prima e ultima di ogni Parte a stop.t e +2 s, le intermedie a +1 s, la VF a +2/+10/+20/+30 s. Per tutte: copertina e primi 90–100 s (spiegone in P2), 16 fotogrammi sparsi per Parte, ultimi 75 s. Immagini (foto, carte) guardate a occhio: nessuna deformata. Non fatti: controllo_rapido.py (video non scaricati), silencedetect, sha dei pezzi (non esiste ramo revisione per Storia), timeline/vtt, tagli a metà frase, voce.

### Storia III · Lez. 4 · Mondi in trasformazione · 1 Parte · ESITO: OK
Verificato: durata 3675 = CFG 3675 (Vimeo ricaricato il 29/12). Soste Q1–Q6 e VF (375, 895, 1528, 2107, 2970, 3282, 3577 s) tutte sulla scheda blu Quiz col titolo giusto; VF sulla scheda «Verifica di sbarramento · Quiz». DIFETTO DI IERI CHIUSO: dopo la VF non ci sono più le 10 domande con la risposta: 3577 verifica, 3590 «Fine della lezione», 3593–3599 sigla «Grazie per l'attenzione» con avviso diritti, 3600 intro «Compiti», 4 compiti uno alla volta con bordo giallo, riga finale «Svolgi i compiti qui sotto e premi Consegna…» (3670 s). Compiti uguali a CT.ap (4). Copertina «Mondi in trasformazione» senza riquadro, docente dopo ~1:30; piè di pagina «STORIA III · Pagina N»; max 3 card; fondo bianco; schede blu a tutto schermo.
Non verificato: 25:25 (scheda vuota), 12:02 (card al piè di pagina) e 28:06–30:47 (schermata ferma) di ieri non ricontrollati; controllo rapido, pause mute, tagli, voce.
Difetti: nessuno nuovo.

### Storia III · Lez. 9 · Monarchie tra XIV e XV secolo · 2 Parti · ESITO: MIGLIORIE
Verificato: P1 3667 = CFG 3666,8 (video del 11/12, non ricaricato: Vimeo modificato 29/12); P2 1718 = CFG 1718 (nuovo 29/12). Soste P1 Q1 2191, Q2 3575; P2 Q3 1007, Q4 1437, VF 1630: tutte su Quiz/Verifica giusti. DIFETTO BLOCCANTE DI IERI CHIUSO (P2): dopo la VF (27:09) restano ~12 s: «Fine della lezione» 27:19, sigla «Grazie per l'attenzione» con avviso diritti 27:23, intro «Compiti» 27:29, 4 compiti + riga finale (28:32). Nessuna domanda con risposta, nessuna scheda vuota lunga (27:33 è la transizione). P1 chiude con «Fine della prima parte» e avviso diritti. Spiegone P2 con 2 mappe del docente costruite a rami (0:30, 1:00). Mappa P2 15:54 costruita ramo per ramo, legenda BES. Piè di pagina «STORIA III · Pagina N».
Non verificato: controllo rapido, pause mute, tagli, voce, P1 oltre i campioni.
Difetti:
- [MIGLIORIA] P1, 0:38–0:52 (visto fino a 0:52; docente vero a 1:20) — il riquadro del docente è bianco con un segno nero «V» finché non parla (difetto di ieri NON chiuso: il video di P1 non è stato ricaricato).
- [MIGLIORIA] P2, 0:30 (spiegone, mappa «Come avviene il declino dei poteri universali?») — il nodo in basso copre la scritta del piè di pagina («TORIA III»).

### Storia V · Lez. 5 · La Rivoluzione russa e la nascita dell'URSS · 2 Parti · ESITO: MIGLIORIE
Verificato: P1 2748 = 2748; P2 2143 = 2143 (entrambe nuove 29/12). Soste P1 Q1–Q4 (705, 1324, 1917, 2635), P2 Q5–Q9 e VF (450 … 2064): tutte sulla scheda Quiz/«Verifica finale» giusta, nessuna risposta. DIFETTO BLOCCANTE DI IERI CHIUSO: la mappa «Come avviene la Rivoluzione di febbraio?» ora è grande e leggibile, legenda BES in alto a destra, costruita ramo per ramo, sia in P1 (21:15–21:30, prima del ripasso) sia nello spiegone di P2 (0:45–1:05, e «Come si svolge la Rivoluzione di ottobre?» a 1:20). P1 finisce con «Per oggi è tutto» e sigla con avviso diritti (45:44–45:47). P2: sigla con diritti (34:33), 4 compiti e riga finale (35:37).
Non verificato: controllo rapido, pause mute, ripasso finale P2 (la 5ª card tagliata di ieri a 34:03 non rivista), tagli, voce.
Difetti:
- [MIGLIORIA] P1 0:25–1:30 e P2 0:25 — copertina «La rivoluzione russa» invece di «La Rivoluzione russa e la nascita dell'URSS» (non chiuso).
- [MIGLIORIA] P2, 34:38–35:37 — dopo la sigla non c'è l'intro «Compiti» scura con jingle: si passa a una pagina bianca «ORA TOCCA A TE · Compiti» (a 34:38 «Compiti» si sovrappone un attimo a «Grazie»); la riga finale è testo semplice, senza bordo.
- [MIGLIORIA] P2, 34:23–34:33 — la sigla finale parte come dissolvenza dalla scheda «Verifica finale» (titolo e avviso diritti insieme): c'è, ma senza «Fine della lezione» a sé.

### Storia V · Lez. 6 · Il primo dopoguerra (1919-1925) · 1 Parte · ESITO: MIGLIORIE
Verificato: 3121 = CFG 3121 (nuovo 29/12). Soste Q1–Q8 e VF (769 … 3026) tutte su Quiz/«Verifica finale · Il primo dopoguerra (1919-1925)», nessuna risposta. DIFETTO BLOCCANTE DI IERI CHIUSO: testo delle slide ora grande (card di 3–4 righe, 2 card per slide, non più 4); glossario non più minuscolo (non campionato, slide viste a 5:46, 11:33, 17:20, 23:07, 28:53, 46:14 leggibili). Compiti: intro «Fine della lezione · Compiti» a 3035, 4 compiti uno alla volta con bordo giallo e riga «Per finire · Svolgi i compiti…» (3115).
Non verificato: controllo rapido, pause mute sulle mappe, schermata ferma 3,8 min di ieri, tagli, voce.
Difetti:
- [MIGLIORIA] P1 0:25–1:30 — copertina «Il primo dopoguerra» senza «(1919-1925)» (la scheda VF lo ha).
- [MIGLIORIA] P1, 50:25–50:35 — manca la sigla finale con «Grazie per l'attenzione» e avviso diritti: dalla VF (3025) si va in 10 s alla scheda «Compiti» (3035) e poi a pagine compiti su fondo bianco.
- [MIGLIORIA] P1, 5:46–46:14 — nessun approfondimento animato campionato (solo pillole di ripasso); le carte d'Europa (11:33, 17:20) hanno scritte piccole.

### Storia V · Lez. 7 · Gli Stati Uniti dal boom economico al New Deal · 1 Parte · ESITO: BLOCCANTE
Verificato: 3197 = CFG 3197,4 (video del 6/12, non ricaricato; Vimeo modificato 29/12). Soste Q1–Q5 e VF (821 … 3105) su Quiz/«Verifica finale · Dal boom economico al New Deal», nessuna risposta. Sigla finale con diritti ora presente (3124); «Per oggi è tutto» 3114. Compiti 4 uguali a CT.ap.
Difetti:
- [BLOCCANTE, da confermare, NON chiuso] P1, 27:40–28:10 — la mappa «Qual è la situazione economica e sociale degli Stati Uniti dopo la guerra?» (centro «I ruggenti anni Venti»: crescita economica, cambiamenti nel costume, fenomeni negativi) compare dopo l'argomento 3 («Isolazionismo, razzismo e proibizionismo») e prima del suo schema di ripasso (28:16) e del quiz Q3 (28:47). È costruita ramo per ramo, leggibile, ma il centro è l'argomento 1. Il terzo ramo («fenomeni negativi: diffidenza verso immigrati e paura dei comunisti») tocca l'argomento 3: la master decide se è una mappa unica del docente messa lì apposta o una mappa nell'argomento sbagliato. Ieri stesso punto.
- [MIGLIORIA] P1, 52:12–53:16 — nessuna intro «Compiti» scura con jingle: dopo la sigla si va a pagine bianche con 2 compiti per schermata; manca la riga finale «Svolgi i compiti qui sotto e premi Consegna…» (nei fotogrammi 3194 e 3196 si vede solo il compito 4).
- [MIGLIORIA] P1, tutte le slide — piè di pagina «STORIA» senza «V» (le schede blu hanno «STORIA V»).
- [MIGLIORIA] P1 0:25 — copertina «GLI STATI UNITI: DAL BOOM ECONOMICO AL NEW DEAL» in maiuscolo con due punti, non il titolo esatto.
Non verificato: controllo rapido, pause mute, approfondimenti degli argomenti 2 e 3, tagli, voce.

### Storia V · Lez. 9 · L'Italia del regime fascista · 2 Parti · ESITO: MIGLIORIE
Verificato: P1 2534 = CFG 2533,6 (video del 6/12, non ricaricato); P2 2980 = CFG 2980 (nuovo 29/12). Soste P1 Q1–Q5 (449 … 2462), P2 Q6–Q10 e VF (567 … 2902): tutte su Quiz/«Verifica finale» giusta. DIFETTO BLOCCANTE DI IERI CHIUSO (P2): dopo la VF (48:21) non ci sono più i 92 s di domande mute. Ora: sigla «Grazie per l'attenzione» con diritti a 48:25, «Esercizio 1…4» uno alla volta, riga «Consegna» (49:34). Spiegone P2 con le 2 mappe e immagini. P1 chiude con «A presto», «Grazie per l'attenzione» e avviso diritti (42:11).
Non verificato: controllo rapido, pause mute 5 s sulle mappe, glossario in P2 (non visto nei campioni), schermate con una card ferma 74–115 s di P2, tagli, voce.
Difetti:
- [MIGLIORIA] P1 18:32–18:56 e P2 1:00 (spiegone) — le due mappe del docente hanno il titolo-domanda tagliato a sinistra («…tituita la dittatura fascista?») e sono spinte in alto (legenda e titolo sul bordo): testo tagliato.
- [MIGLIORIA] P2, 11:02 — la nota delle sigle («INFPS = … · INPS = …») va a capo e «Sociale» tocca il piè di pagina (difetto di ieri non chiuso).
- [MIGLIORIA] P2, 48:25–48:35 — manca l'intro «Compiti» di 3,5 s con jingle: dalla sigla si va direttamente a «Esercizio 1».

### Storia V · Lez. 18 · L'Italia repubblicana · 2 Parti · ESITO: MIGLIORIE
Verificato: P1 2643 = 2643; P2 2933 = 2933 (nuovi 29/12). Soste P1 Q1–Q3 (1052, 2398, 2564) e P2 Q4–Q6, VF (1116, 1873, 2726, 2812): tutte su Quiz/«Verifica finale». DIFETTO BLOCCANTE DI IERI CHIUSO (P1 e P2): non compaiono più le slide «Risposta corretta · D / Perché» né le domande; la VF dura 8 s e va in sigla «Grazie per l'attenzione» con avviso diritti (2816–2818) e intro «COMPITI · Esercitazione» (2820); poi 4 compiti e riga «Svolgi i compiti…» (2927). Compiti = CT.ap (4). Spiegone P2 con immagini e mappe (2:00–2:30 verificato). P1: glossario 44:33, riepilogo finale 43:28 (a 2568–2637 s).
Non verificato: controllo rapido, pause mute, fine di P1 (ultimi 6 s: ripasso finale fino a 2637, nessuna sigla/«Fine della prima parte» vista), mappa «Come nasce la Repubblica italiana?» (40:48 di ieri), tagli, voce.
Difetti:
- [MIGLIORIA] P1 e P2, slide — piè di pagina «STORIA» senza «V» (le schede blu hanno «STORIA V»); pagina fino a 112 (non chiuso).
- [MIGLIORIA] P1, ultimi secondi 2637–2643 — dopo il riepilogo finale non si vede «Fine della prima parte»/sigla (da confermare).
- [MIGLIORIA] P2, 5:25 — nell'argomento 4 la cartina del confine orientale ha didascalie illeggibili (come ieri).

### Storia V · Lez. 21 · Il mondo dal 2001 ad oggi · 2 Parti · ESITO: OK
Verificato: P1 2583 = CFG 2582,8 (video del 7/12, non ricaricato); P2 2948 = 2948 (nuovo 29/12). Soste P1 Q1–Q3 (989, 1491, 2479), P2 Q4–Q7 e VF (925 … 2846): tutte su Quiz/Verifica giusta. DIFETTO BLOCCANTE DI IERI CHIUSO (P2): dopo la VF (47:25) non c'è più il blocco di 4–5 min con risposta evidenziata: 47:35 «Fine della lezione», 47:42–47:46 sigla «Grazie per l'attenzione» con avviso diritti, 47:50 intro «Compiti» (stessa durata ~3,5 s), 4 compiti uno alla volta e riga finale (48:53). P1 chiude con «Fine della prima parte» e avviso diritti (42:56). Spiegone P2 con foto e mappa leggibile. Compiti = CT.ap (4). Copertina senza riquadro, docente a ~0:50. Piè di pagina «STORIA V · Pagina N».
Non verificato: controllo rapido, pause mute, schede quiz ferme ~70 s di P1 (41:19→42:27: restano 4 s di scheda dopo la sosta, poi «Fine»: sembra risolto ma non misurato), tagli, voce.
Difetti: nessuno bloccante. Nota: a 19:02–19:10 di P1 una foto entra sulla card (transizione, non difetto).

## Conteggio G8 (8 lezioni): OK 2 (Storia III lez. 4, Storia V lez. 21) · MIGLIORIE 5 (III lez. 9, V lez. 5, 6, 9, 18) · BLOCCANTE 1 (Storia V lez. 7).
Bloccante: Storia V lez. 7, P1 27:40–28:10 — mappa dell'argomento 1 («I ruggenti anni Venti») dopo l'argomento 3 e prima del suo quiz (da confermare dalla master: potrebbe essere la mappa unica del docente).

# G9 · righe 66-74 di tags74.txt · controllo leggero Blocco 2 (29/12)

### Storia dell'arte V · Lez. 3 · Il Realismo · ESITO: MIGLIORIE
Verificato: video Vimeo (caricato 29/12 00:41, quindi dopo il difetto di ieri). Durata Vimeo = CFG.dur (P1 2671 s, P2 2114 s). Soste a t, t+2, t+6: P1 Q1 9:15, Q2 21:43, Q3 44:23 e P2 Q4 18:22, Q5 31:59 cadono tutte sulla scheda blu «Quiz N»; VF 33:36 sulla scheda «Verifica finale» (80%). Nessuna risposta svelata (le schede sono solo titolo + «5 domande · almeno l'80%»). Difetto di ieri CHIUSO: a 39:34 la slide «La Mole Antonelliana» ora mostra la vera Mole di Torino (guglia); a 14:50 Crystal Palace, 24:43 Galleria V. Emanuele, 34:37 Eclettismo coerenti. Piè di pagina delle schede quiz ora «STORIA DELL'ARTE V» (chiuso). Sparsi: 8 fotogrammi per Parte (fondo bianco, schede blu, tondo/riquadro con fascia gialla, max 3 card, nessun segnaposto). P2 coda ogni 15 s: glossario, ripasso finale, mappa «Che cos'è il Realismo in Italia?» con legenda, verifica, intro «Compiti», 4 compiti uno alla volta con bordo giallo, riga finale «Svolgi i compiti qui sotto e premi Consegna…» (ultimi secondi); CT.ap della pagina = 4 compiti, uguali ai 4 mostrati (testo letto sulla pagina). P1 chiude con «Grazie per l'attenzione» + avviso diritti.
Non verificato: audio/LUFS e pause mute (video visto a 720p a fotogrammi, niente controllo_rapido); tagli a metà frase; sincronia; deformazione immagini (originali non confrontati, a occhio nessuna deformata); jingle; mappa ramo per ramo.
Difetti:
- [MIGLIORIA] Parte 2, 33:44–33:59 — dopo la verifica non si vede la sigla finale con l'avviso diritti prima di «Compiti» (dubbio, campionamento 15 s).
- [MIGLIORIA] Parte 2, 32:44–33:29 — ripasso finale e glossario su fondo bianco, non blu scuro a tutto schermo.
- [MIGLIORIA] Parte 1, 4:56 — approfondimento: immagine piccola a destra (dubbio, come ieri).

### Storia dell'arte V · Lez. 5 · Oltre l'Impressionismo · 2 Parti · ESITO: MIGLIORIE
Verificato: Vimeo (caricato 18/12, ricodificato/modificato 29/12 12:10; il video è quello di ieri). Durata Vimeo = CFG.dur (P1 3367 s, P2 1125 s). Soste a t, t+2, t+6: P1 Q1 23:01, Q2 35:04, Q3 44:49, Q4 56:00 (3360 s, a 7 s dalla fine) e P2 Q5 8:46, Q6 13:48 sulle schede blu «Quiz» col titolo dell'argomento; VF 16:44 sulla scheda «Verifica finale» (10 domande, 80%). Nessuna risposta svelata (solo titolo e «5 domande»). Compiti nell'ultima Parte: CT.ap = 4, mostrati 4 uno alla volta con bordo giallo («Compito N di 4»), con intro «Compiti» a 17:00 e riga finale «Svolgi i compiti qui sotto e premi Consegna…» negli ultimi secondi (visti a D−6, −3, −1). Spiegone a inizio Parte 2 e glossario/ripasso finale/mappa «Che cos'è il Post-Impressionismo?» (legenda, 4 artisti, costruita ramo per ramo a 16:00–16:30) visti. Sparsi 8+8 fotogrammi: fondo bianco, schede blu, riquadro con fascia gialla, max 3 card, immagini coerenti (Tour Eiffel, Seurat, Gauguin, Van Gogh, Cézanne, Rodin, Medardo Rosso), nessun segnaposto. Audio sul flusso Vimeo (360p, ebur128): P1 −16,0 LUFS, picco −0,5 dBFS; P2 −16,1 LUFS, picco −1,1 dBFS.
Non verificato: picco sul file originale (la misura è sul flusso ricodificato da Vimeo, che può alzarlo: da controllare sul file della master); pause mute; tagli a metà frase; sincronia; deformazione immagini (originali non disponibili, a occhio nessuna deformata); sigla finale con avviso diritti (P2 dopo 16:50: non si vede una scheda diritti tra verifica e compiti); mappe ramo per ramo con la voce.
Difetti:
- [MIGLIORIA] Parte 1, picco audio −0,5 dBFS sul video Vimeo (limite −1 dBTP): come ieri, non chiuso; sulla Parte 2 è −1,1 (in regola). Se anche l'originale è oltre −1 è difetto di audio (§12), da riverificare.
- [MIGLIORIA] Parte 1 e 2, tutte le schede quiz (23:01, 35:04, 44:49, 56:00; 8:46, 13:48) — piè di pagina «STORIA DELL'ARTE» invece di «Storia dell'arte V» (come ieri, non chiuso; la Verifica finale ha invece «STORIA DELL'ARTE V»).
- [MIGLIORIA] Parte 2, 16:50–17:00 — manca la sigla finale con l'avviso diritti prima di «Compiti» (come ieri, non chiuso).
- [MIGLIORIA] Parte 2, 16:00 — la mappa Post-Impressionismo occupa solo il terzo alto dello schermo con scritte piccole (circa 30 px a 1080p, sotto 34 px), come ieri; glossario 14:45 con definizioni piccole (come ieri).

### Storia dell'arte V · Lez. 6 · Simbolismo e Art Nouveau · 1 Parte · ESITO: BLOCCANTE
Verificato: video Vimeo (caricato 29/12 00:34, dopo i difetti di ieri). Durata Vimeo 3503 s = CFG.dur 3503 s (ieri 3505,6 vs 3332,5: CHIUSO, pagina e video sono la stessa versione). Soste a t, t+2, t+6: Q1 11:19, Q2 20:58, Q3 32:04, Q4 42:04, Q5 49:01 cadono sulle schede «Quiz N» (blu, «Pausa del video · Quiz») e VF 56:30 sulla scheda «Verifica finale · Verifica di sbarramento»: soste ieri sbagliate, ora CHIUSE. Nessuna risposta svelata (schede con solo titolo e «5 domande · serve almeno l'80%»). Compiti: CT.ap = 4, mostrati 4 uno alla volta con bordo giallo (56:53–58:08); intro «Compiti» presente. Fotogrammi sparsi e coda ogni 15 s: fondo bianco, schede blu, docente nel riquadro con fascia gialla, piè di pagina «STORIA DELL'ARTE V» + Pagina N, immagini coerenti (Bouillon Julien, Moreau, Horta, Secessione, Gaudí, Chicago), nessun segnaposto.
Non verificato: audio/LUFS e pause mute (non ho misurato: ieri picco −1,0 e pause 4,3 s e 3,9 s sulle mappe, non riverificate); tagli a metà frase; sincronia; deformazione immagini (originali non disponibili, a occhio nessuna deformata); sigla finale con avviso diritti tra 56:38 e 56:53 (non campionata); riga finale «Svolgi i compiti…» (ultimo fotogramma campionato 58:08, video termina 58:23); mappa ramo per ramo con la voce.
Difetti:
- [BLOCCANTE] Parte 1, 54:23–54:38 circa — difetto di ieri NON chiuso: la mappa «Che cos'è l'Art Nouveau?» compare intera con scritte di circa 10–12 px a 1080p (illeggibile, sotto i 34 px; a 1080p visto a 3262 s). Poi la mappa «Come si sviluppa l'Art Nouveau?» (54:38–56:23) è ingrandita e fatta scorrere con il taglio dei bordi (a 55:53 «Vereinigung… Secession» tagliato a sinistra, a 56:08 immagini tagliate in alto) e a 51:53 la mappa sovrappone il titolo. Se la master considera la mappa intera una panoramica d'insieme, scende a MIGLIORIA.
- [MIGLIORIA] Parte 1, 56:38–56:53 — dopo la verifica non si vede la sigla finale con avviso diritti prima di «Compiti» (dubbio, campionamento 15 s).

### Storia dell'arte V · Lez. 7 · Le Avanguardie a Parigi · 1 Parte · ESITO: MIGLIORIE
Verificato: Vimeo (caricato 18/12, modificato 29/12; il video è lo stesso di ieri, è cambiata la pagina). Durata Vimeo 3340 s = CFG.dur 3340 s (ieri pagina 3201,8: CHIUSO). Le 8 soste a t, t+2 (e t+6): Q1 8:59, Q2 17:58, Q3 23:21, Q4 30:02, Q5 38:30, Q6 42:55, Q7 51:11 cadono tutte sulla scheda blu «Quiz» col titolo giusto; VF 54:02 sulla scheda «Verifica finale · Le Avanguardie a Parigi» (10 domande, 80%): soste ieri sbagliate, ora CHIUSE. Nessuna risposta svelata (schede solo titolo). Compiti: CT.ap = 4 (testo letto sulla pagina); nel video 4 compiti uno alla volta con bordo giallo (54:25–55:25) e scheda «Consegna» con la riga «Svolgi i compiti qui sotto e premi Consegna…» (visti a D−10…D−1); sigla finale «Grazie per l'attenzione» con avviso diritti a 54:08–54:15 (ieri mancante: CHIUSO). Glossario, riepilogo finale, mappa finale «Che cosa sono le Avanguardie?» costruita ramo per ramo con legenda, mappa «Che cos'è il Cubismo?». Sparsi 8 fotogrammi + coda ogni 15 s: fondo bianco, riquadro con fascia gialla, max 3 card, immagini coerenti (Grand/Petit Palais, Matisse, Picasso), nessun segnaposto.
Non verificato: audio/LUFS e pause mute; tagli a metà frase; sincronia; deformazione immagini (originali non disponibili, a occhio nessuna deformata); mappa a 37:06 solo a occhio.
Difetti:
- [MIGLIORIA] Parte 1, 52:40 circa — scheda blu vuota (solo logo) per circa 4 s tra il riepilogo e la mappa (probabile pausa muta tra 2,5 e 5 s, non misurata).
- [MIGLIORIA] Parte 1, 37:06 e 52:55–53:55 — nelle mappe il titolo «Che cos'è il Cubismo?» / «Che cosa sono le Avanguardie?» è tagliato in alto dal bordo dello schermo.
- [MIGLIORIA] Parte 1, tutte le schede quiz (8:59 … 51:11) — piè di pagina «STORIA DELL'ARTE» invece di «Storia dell'arte V» (come ieri, non chiuso).

### Tecnologie · Lez. 1 · Preparazione · 3 Parti · ESITO: MIGLIORIE
Verificato: Vimeo (caricato 29/12 06:19, dopo il difetto di ieri). Durate Vimeo = CFG.dur (P1 2946 s, P2 2740 s, P3 2622 s). Soste a t, t+2 (+6): Q1 8:39, Q2 22:06, Q3 33:26, Q4 46:50 (P1), Q5 12:04, Q6 21:49, Q7 32:11, Q8 43:47 (P2), Q9 17:03, Q10 32:05 (P3) tutte sulla scheda blu «Metti alla prova · Quiz» («5 domande · serve almeno l'80%»); VF 38:09 sulla scheda blu «Quiz» con «20 domande · per continuare serve almeno l'80%» (è la verifica, ma la scheda si chiama «Quiz»). Difetto di ieri «risposte svelate» CHIUSO: seguita la Q1 per 90 s (8:39–10:11, domande 1–4) e la verifica 38:15–39:40 (domande 1–9): le opzioni appaiono una alla volta con bordo giallo (come lettura), nessuna spunta ✓, nessuna opzione verde, nessuna spiegazione. Compiti: CT.ap = 5 (solo P3, ultima Parte; P1 e P2 senza compiti, corretto); nel video 5 compiti numerati con bordo giallo (42:27–43:27) e poi scheda blu «Svolgi i compiti qui sotto e premi Consegna: arrivano alla docente nel tuo quaderno dei compiti» (visti a D−10…D−1). Sigla finale «Grazie per l'attenzione» a 42:12. Fogli sparsi (8 per Parte): fondo bianco, schede di ripasso blu a tutto schermo, tondo con fascia gialla «Prof.ssa Piera Caputi», max 3 card, nessun segnaposto.
Non verificato: audio/LUFS e pause mute (ieri ≥6 s su ogni quiz: il fatto che ora la scheda «Quiz» duri 2–6 s con domande che scorrono dopo non l'ho misurato); tagli a metà frase; sincronia; deformazione immagini (originali non disponibili, a occhio nessuna deformata); mappe ramo per ramo; avviso diritti sotto la sigla finale (a 42:12 si vede solo logo e «Grazie», nessun testo diritti leggibile a 720p); fotogrammi P2 sparsi e coda P1/P2 non guardati.
Difetti:
- [MIGLIORIA] Parti 1, 2, 3, tutte le schede-domanda (es. P1 8:41–9:03, P3 38:15) — la scritta «QUIZ · DOMANDA N DI 5» è tagliata dal bordo alto dello schermo; il titolo di 2 righe (8:55–9:03, 38:35) passa sotto la prima risposta e resta coperto («1007/2011?» tagliato). Come ieri, non chiuso.
- [MIGLIORIA] Parti 1–3 — piè di pagina «Tecnologie dei materiali e dei processi produttivi e organizzativi della moda · Tecnico Sistema Moda · III anno» senza «Pagina N» (come ieri, non chiuso).
- [MIGLIORIA] Parte 3, 42:12–42:27 — manca l'intro «Compiti» con jingle: dalla sigla si passa subito a «Rispondi alle seguenti domande», titolo che in alto è tagliato («COMPITI» sul bordo).
- [MIGLIORIA] Parte 3, 38:09 — la scheda della verifica si intitola «Quiz» (non «Verifica di sbarramento»).
- [MIGLIORIA] Parte 1, 21:49 e 32:44 — le pillole di ripasso hanno la scritta «RIPASSO» sul bordo superiore, quasi tagliata.

### Tecnologie · Lez. 3 · Filatura · 2 Parti · ESITO: BLOCCANTE
Verificato: Vimeo (caricato 28/12 11:41; il video non è stato ricaricato dopo l'esito di ieri, modificato solo 29/12 12:12). Durata Vimeo contro CFG.dur: P1 3511 s contro 3379,33 (−131,7 s), P2 3494 s contro 3182,43 (−311,6 s). La pagina non è stata rigenerata. Soste guardate a t, t+2, t+6 (tutte e 11): nessuna cade sulla scheda Quiz.
Soste: P1 Q1 10:43 mappa 1 in costruzione; Q2 21:21 approfondimento «I filatoi»; Q3 33:29 docente («I filati e le loro lavorazioni»); Q4 43:38 docente («La torsione»); Q5 56:09 docente («I filati a fantasia»). P2 Q6 13:22 mappa 1; Q7 19:20 docente («La titolazione»); Q8 30:34 docente; Q9 45:15 docente («La sicurezza sul lavoro in filatura»); Q10 51:01 docente («Campionari e analisi dei difetti»); VF 52:53 docente (stessa slide). Nel video P2 le vere schede sono «Quiz» a 54:59 e «Verifica finale · 18 domande» a 56:44.
Compiti: CT.ap = 5 (P2, ultima Parte); nel video P2 5 compiti numerati «Compito N di 5» (57:14–57:59) dopo «Grazie per l'attenzione» (56:59): presenti; la riga finale «Svolgi i compiti…» non vista (ultimo campione 57:59, video 58:14).
Non verificato: audio e pause mute; tagli a metà frase; deformazione immagini; sigla finale con avviso diritti (a 56:59 solo «Grazie» e logo); mappe ramo per ramo; fotogrammi sparsi di P1 e P2 non guardati (esito già deciso dalle soste).
Difetti:
- [BLOCCANTE] Parte 1, soste Q1 10:43, Q2 21:21, Q3 33:29, Q4 43:38, Q5 56:09 — il quiz si ferma sul docente o sulla mappa, non sulla scheda Quiz; CFG.dur 3379,33 s contro video 3511 s. Difetto di ieri NON chiuso.
- [BLOCCANTE] Parte 2, soste Q6 13:22, Q7 19:20, Q8 30:34, Q9 45:15, Q10 51:01, VF 52:53 — idem; CFG.dur 3182,43 s contro 3494 s. La verifica di sbarramento non compare al momento giusto: gli alunni non la fanno.
- [MIGLIORIA] Parte 2, 57:14–57:59 — compiti su fondo bianco con titolo «Compiti» tagliato in alto, senza intro «Compiti» a parte né riga finale vista; piè di pagina senza «Pagina N».

### Tecnologie · Lez. 4 · Tessitura, Parte I · 2 Parti · ESITO: MIGLIORIE
Verificato: Vimeo (caricato 28/12 05:32; modificato 29/12). Durate Vimeo = CFG.dur (P1 2117 s, P2 2727 s): difetto di ieri (−119 s e −174 s) CHIUSO. Soste a t, t+2, t+6: P1 Q1 8:04, Q2 15:47, Q3 22:18, Q4 35:09 e P2 Q5 10:54, Q6 17:00, Q7 29:24, Q8 42:35, VF 43:59 tutte sulla scheda blu «Quiz · <argomento>» («5 domande · serve almeno l'80%») e, per VF, «Verifica finale · Tessitura · Parte I» («12 domande»): ieri sbagliate, ora CHIUSE. Nessuna risposta svelata (le schede quiz sono solo titolo). Compiti: CT.ap = 5 (P2, ultima Parte); nel video 5 compiti uno alla volta con bordo giallo («Compito N di 5», 44:12–45:12; il 3° non campionato) e riga finale «Svolgi i compiti qui sotto e premi Consegna…» (visti a D−10…D−1). Sigla «Grazie per l'attenzione» a 44:05. Glossario, ripasso finale, mappe del docente con legenda e colori BES (41:27), fine Parte 1 «La videolezione continua nella Parte 2». Sparsi 8 fotogrammi P1 + coda P2 ogni 15 s: tondo con fascia gialla «Prof.ssa Piera Caputi», max 3 card, immagini coerenti (navetta, armature).
Non verificato: audio/LUFS e pause mute; tagli a metà frase; sincronia; deformazione immagini (originali non disponibili, a occhio nessuna deformata); mappe ramo per ramo; spiegone in apertura Parte 2 (primi minuti non campionati); avviso diritti sotto «Grazie» (a 720p non leggibile); sparsi P2 non guardati.
Difetti:
- [MIGLIORIA] Parti 1 e 2, quasi ogni slide (es. P1 3:55, 7:50, 11:45, 15:40, 19:36, 23:31, 31:21; P2 41:57, 42:12) — il titolo in alto è tagliato dal bordo dello schermo (metà delle lettere fuori), anche su ripasso e mappe («…maglia e le strutture decorative?»).
- [MIGLIORIA] Parte 2, 43:57 e Parte 1, 27:26 — scheda blu vuota (circa 3 s).
- [MIGLIORIA] Parte 2, 44:12–45:12 — compiti su fondo bianco, titolo «Compiti» tagliato in alto, nessuna intro «Compiti» a parte; piè di pagina senza «Pagina N».
- [MIGLIORIA] Parti 1–2 — piè di pagina «Tecnologie dei materiali e dei processi produttivi e organizzativi della moda · Pagina N» e nelle schede blu mancano piè di pagina e logo (schede più semplici del modello).

### Tecnologie · Lez. 6 · Nobilitazione · 2 Parti · ESITO: MIGLIORIE
Verificato: Vimeo (caricato 28/12 22:27, dopo l'esito di ieri). Durate Vimeo = CFG.dur (P1 2667 s, P2 3122 s). Soste a t, t+2, t+6: P1 Q1 9:59, Q2 20:38, Q3 31:03, Q4 42:14 e P2 Q5 11:22, Q6 25:36, Q7 39:36, VF 43:55 tutte sulla scheda blu «Argomento N · QUIZ» («5 domande · serve almeno l'80%») e VF su «Fine della lezione · Verifica di sbarramento». Difetto di ieri «risposta giusta evidenziata con spunta e spiegazione» CHIUSO: seguite P1 la Q1 per 40 s (10:05–11:30: domande 1–4) e P2 la verifica 44:01–45:43 e 48:02–50:32 (domande 1–4, 9–12): le quattro opzioni A–D restano tutte uguali (bordo neutro), nessuna spunta, nessun verde, nessuna spiegazione. Silencedetect (≥1 s, −45 dB) su P1 10:00–11:00 (quiz con domande): nessuna pausa muta (e la schermata della domanda 1 dura circa 33 s, con audio). Compiti: CT.ap = 5 (P2, ultima Parte); nel video scheda «Fine della lezione · Compiti» (50:47), 5 compiti uno alla volta con bordo giallo (51:02–51:47) e riga finale «Svolgi i compiti qui sotto e premi Consegna…» (D−10…D−1). Sparsi P1: tondo con fascia gialla «Prof.ssa Piera Caputi», max 3 card, schede blu, approfondimento «i momenti della tintura» con acquerello, nessun segnaposto.
Non verificato: audio/LUFS e pause mute fuori dalle finestre; tagli a metà frase; sincronia; deformazione immagini (originali non disponibili; l'acquerello 19:45 a occhio non deformato); sigla finale con avviso diritti (tra 50:32 e 50:47 non c'è una scheda diritti campionata); spiegone di apertura P2 e sparsi P2 non guardati; mappe ramo per ramo.
Difetti:
- [MIGLIORIA] Parte 1, tutte le slide del docente e ripassi (es. 4:56, 14:49, 24:41, 29:38, 34:34, 39:30) — in alto a destra c'è un frammento di testo «…ONE» (resto di un'etichetta tagliata) e il titolo sta sul bordo superiore.
- [MIGLIORIA] Parte 2, 50:47 — «Fine della lezione · Compiti» al posto della sigla finale con avviso diritti (non vista); i compiti hanno testo piccolo (circa 20 px a 1080p).
- [MIGLIORIA] Parti 1–2 — piè di pagina «Tecnologie dei materiali… · Pagina N» (ok, nessun nome del docente), ma lungo e di colore chiaro su fondo blu.

### Tecnologie · Lez. 7 · Nobilitazione, Parte II · 2 Parti · ESITO: MIGLIORIE
Verificato: Vimeo (caricato 28/12 05:34). Durate Vimeo = CFG.dur (P1 2540 s, P2 2778 s): difetto di ieri (−98,9 s e −208,5 s) CHIUSO. Soste a t, t+2, t+6: P1 Q1 5:19, Q2 15:55, Q3 27:02, Q4 36:59, Q5 40:48 e P2 Q6 9:19, Q7 18:54, Q8 29:54, Q9 43:04, VF 44:51 tutte sulla scheda blu «Pausa del video · Quiz N» (con titolo dell'argomento) e VF su «Verifica di sbarramento · Verifica finale (80%)»: ieri sbagliate, ora CHIUSE; dopo la sosta il video passa all'argomento successivo (nessuna domanda nel video, quindi nessuna risposta svelabile). Compiti: CT.ap = 5 (P2, ultima Parte); nel video scheda «Da svolgere · Compiti» (45:03), 5 compiti uno alla volta con bordo giallo (45:18–46:03) e riga «Svolgi i compiti qui sotto e premi Consegna…» (D−10…D−1). Sigla finale: avviso diritti visibile a 44:57 (testo piccolo e sbiadito sulla scheda verifica). Glossario, ripasso finale, mappe del docente con legenda (mappa «Controllo qualità e sicurezza» 42:18 costruita ramo per ramo), schede blu a tutto schermo, tondo con fascia gialla. Sparsi P1 (8): max 3 card, nessun segnaposto, piè di pagina «TECNOLOGIE … DELLA MODA» + Pagina N.
Non verificato: audio/LUFS e pause mute; tagli a metà frase; sincronia; deformazione immagini (originali non disponibili); spiegone di apertura P2 e sparsi P2 non guardati; avviso diritti a 44:57 non leggibile a 720p (sembra presente).
Difetti:
- [MIGLIORIA] Parti 1 e 2, molte slide e mappe (es. P1 4:42, 9:24, 14:06, 18:48, 23:31, 28:13, 32:55; P2 42:18, 44:33, 44:48) — in alto l'etichetta di sezione è tagliata («…APEVI?», «…LLE NOBILITAZIONI», «…RA E STABILITÀ DIMENSIONALE») e il titolo delle mappe è coperto a sinistra («…ntrollo qualità e la sicurezza?»).
- [MIGLIORIA] Parte 1, 4:42 e 14:06 — approfondimenti «Sai come… / Sai quanto…» con una sola card e schermo vuoto per metà.
- [MIGLIORIA] Parte 2, 44:57 — avviso diritti molto piccolo e sbiadito (non 24 px bianco).
