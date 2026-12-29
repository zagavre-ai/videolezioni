# RAPPORTO DI REVISIONE · Origine animale (Scienza e cultura dell’alimentazione, III-IV Alberghiero)

Tag: `alb-alimentazione-III-IV-lez05` · Docente: Prof.ssa Piera Caputi (regole Caputi) · Consegna: 28–29/12.

## 1. Cosa si consegna
| Parte | Durata (min) | Fotogrammi | Peso (MB) | LUFS | Picco (dBTP) | Pause mute > 2,5 s | Controllo rapido |
|---|---|---|---|---|---|---|---|
| 1 | 55.14 | 99256 | 377 | -16.6 | -2.0 | 0 | OK |
| 2 | 46.46 | 83624 | 347 | -16.7 | -3.2 | 0 | OK |

- Video 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica finale per Parte. Fotogrammi = durata × 30. Il picco è misurato sul file finale già in AAC.
- **Divisione in due Parti** dopo l’argomento «Conservazione, salumi e carne processata» (la lezione dura circa 101 minuti). Parte 1 = introduzione, carne, classificazione, conservazione (circa 55 min); Parte 2 = spiegone, valore nutrizionale e sostenibilità, prodotti ittici, molluschi e crostacei, glossario, ripasso finale, mappe, verifica, sigla finale, compiti (circa 46 min). **La Parte 2 è sotto i 50 minuti**: non si allunga (CLAUDE.md §3.6); se la master preferisce Parte 1 più corta, l’argomento 3 si può spostare in Parte 2 (la Parte 2 supererebbe i 65 minuti, quindi la divisione attuale resta la più equilibrata).
- Dispensa A4 orizzontale con strato di testo invisibile (OCR sui fotogrammi del video finale), PDF delle mappe con copertina «MAPPE», sottotitoli `.vtt` (spenti all’avvio, fatti sul video finale), `timeline_ParteN.json`, `scheda_pubblicazione_ParteN.json`, `quiz_argomenti.json`, `verifica.json`, `compiti.json`, `tabella_tagli.json`, foglio dei fotogrammi e json del controllo rapido.
- Il peso della Parte 1 (circa 394 MB) è vicino al limite: per restare sotto i 400 MB i pezzi «approfondimento animato» sono codificati a CRF 22 e con uno zoom lento (il resto a CRF 19).

## 2. Da sapere subito (cosa NON è a posto o non è verificato)
0. **Consegna sul ramo bloccata**: il repository GitHub ha superato il limite di spazio e i push sono rifiutati. Tutto è pronto nella cartella locale della chat; la consegna sul ramo `revisione-alb-alimentazione-III-IV-lez05` va fatta appena si libera lo spazio.
1. **Acquerelli in più non arrivati** (la master non può mandarli; usate le immagini disponibili senza ripetere la stessa immagine due volte di seguito). Chiesti:  (`IMG_NUTRIENTI_CARNE`, `IMG_CARNE_PROCESSATA`, `IMG_RISCHI_ITTICI`, `IMG_CONSERVAZIONE_PESCE`). I quattro approfondimenti relativi (A3, A4_1, A5_1, A6_1) usano acquerelli già presenti in altri pezzi (`IMG_SALUMI`, `IMG_COPERTINA`, `IMG_PESCE_FRESCO`) e l’immagine corrisponde all’argomento in modo più generico.
2. **Pronunce non ascoltate** (nessun ascolto umano possibile in questa chat): SEUROP, Anisakis, Salmonella, würstel, IARC, FAO, Omega-3. Le voci sono confrontate con la trascrizione dalla master (`controllo_voci.json`), ma la pronuncia va ascoltata dalla master.
3. **Quiz scritti da noi** (30 domande, 5 per argomento, 3 risposte sbagliate ciascuna) solo con il testo del PDF della prof: vanno approvati dalla master (`quiz_argomenti.json`). I quiz mostrano solo la scheda, mai le risposte.
4. **Verifica di sbarramento**: 10 domande dal test Excel della prof (parole sue). Ogni domanda mostra la risposta giusta e le **prime 3 delle 5 risposte sbagliate** dell’Excel (le altre 2 non entrano nella scheda). Soglia 80% (8 su 10). `verifica.json` ha anche le 6 risposte originali (`tutte`).
5. **Titoli delle mappe 1 e 3**: la prof non ha scritto la domanda come titolo. Domande scritte con parole sue e dichiarate qui (CLAUDE.md §6): «Com’è fatta la carne e che cosa succede dopo la macellazione?» (mappa 1), «Come si conservano e si trasformano la carne e i salumi?» (mappa 3). Stessa cosa per le mappe 2, 4 e 5 («Come si classifica la carne?», «Quali sono rischi, tracciabilità e freschezza dei prodotti ittici?», «Qual è il valore nutrizionale e quale l’impatto ambientale di carne e pesce?»). La mappa 5 copre anche l’argomento 4 (valore nutrizionale), che non ha una mappa propria.
6. **Nessuna «mappa finale unica»**: la prof non ha fatto una mappa unica di lezione, quindi nel finale si vedono le sue cinque mappe una dopo l’altra (4 s ciascuna), senza inventarne una nuova.
7. **Pagine**: alcuni pezzi hanno più schede ma un solo numero di pagina (spiegone, glossario, ripasso finale, compiti, schede quiz): nella dispensa le loro schede ripetono lo stesso «Pagina N» del video. I quiz e la verifica hanno una scheda sola per pagina (domande diverse nel video).
8. **⚠ Accensione delle card NON a posto (difetto noto).** Le card sono le frasi del PDF della prof, agganciate alla voce con un allineamento automatico sulla trascrizione. Il controllo di un agente separato su 14 punti (7 per Parte) dopo la seconda versione dell'allineamento: **5 su 14 entro ±1 s, 7 su 14 entro ±3 s, 7 su 14 fuori** (scarti da −17 a +15 s, in prevalenza card accese troppo presto). La prof dice quasi sempre la frase, ma spesso in un altro ordine o in un altro momento rispetto al PDF, e l'allineamento in ordine non lo segue (`controllo_10punti.md`). Non è corretto in questa consegna: serve un allineamento migliore (per esempio card prese dalle frasi pronunciate) e il rifacimento dei 14 pezzi della prof. Ho scelto di consegnare con il difetto dichiarato perché le parole della prof e il resto sono a posto; la master decide se è bloccante.
8 bis. **Card ferme a lungo.** Con la regola Caputi (max 90 s di schermo fermo) restano card sole oltre 60 s nei pezzi D0 (65 s), D1a (94 s e 73 s), D1b (150 s), D2a (65 e 93 s), D3c (102 s), D4a (63 s), D4b (83 s), D5a (152 e 105 s): la prof parla a lungo su poche frasi del PDF. Il tondo della prof è un video continuo. Non corretto.
8 ter. **SEUROP e altre sigle** non sempre rispiegate: nel ripasso 2 e nel testo del compito 2 la sigla SEUROP compare senza spiegazione (la voce Kore è della master).
8 quater. **Sottotitoli**: numeri scritti in lettere come nel testo per la voce («quindicimilaquattrocento»), e qualche errore di trascrizione automatica residuo; vanno riguardati.
9. **Immagini del PDF della prof piccole**: «muscolo» (301×592), «macello» (875×192) e «tagli» (1112×686) sono state ingrandite con Lanczos (×4, ×3, ×2) più nitidezza leggera, senza cambiare il disegno. L’ingrandimento non crea dettagli nuovi: sono le immagini più deboli del video. Il disegno dei tagli ha una filigrana originale della prof.
10. **Livello audio**: le voci della prof, nella registrazione originale, hanno picchi veri oltre 0 dBFS; per tenere il picco sotto −1 dBTP il limitatore le ha schiacciate: il volume è −16,3/−16,6 LUFS (entro ±1) e il timbro resta tra −13 e −19 dB (tabella 6).
11. **Pause tra una frase e l’altra** della prof: accorciate come da regola Caputi (oltre 1,2 s → 0,6 s). Il risparmio totale è piccolo (circa 14 s).

## 3. Anomalie trovate nel materiale della prof (non toccate, solo segnalate)
- Intestazione del PDF: «Scienze e cultura dell’alimentazione» invece di «Scienza e cultura dell’alimentazione» (usata sempre la forma giusta nelle nostre schede).
- «delbotulino» (r. circa 349): refuso, nelle nostre slide scritto «del botulismo».
- «Mediterraneo,.» (punteggiatura doppia), «specie locali eccessive» (forse «eccedentarie»; scritto come nel PDF), alcune frasi poco chiare alle righe 349–353.
- Molluschi: il PDF dice che «devono essere venduti vivi» per gasteropodi e lamellibranchi e che i cefalopodi «possono essere venduti morti»: riportato così.
- «Esistono 12 zone» FAO ma ne sono elencate 9: riportato come dice la prof.
- «cappone … 3-4 anni» nel PDF sembra voler dire mesi: riportato come dice lei.
- 15.400 litri d’acqua per 1 kg di «carne di vitello»: numero riportato come dice lei; il test Excel lo conferma.
- Raccomandazione sale «circa 9 grammi al giorno»: riportata come detto.
- Frollatura dei bovini 10–15 giorni: riportata come detto.
- Sigle non spiegate nel PDF (DOP, IGP, PP, UA…): nelle voci e sulle schede sono spiegate dove compaiono (C.U.D., R.M., FAO, IARC, SEUROP). Nelle slide della prof compaiono con le sue parole.
- Refusi corretti nelle nostre slide: accenti e maiuscole dei nomi propri (Anisakis, Salmonella, SEUROP, Buonpescato italiano) e nomi scientifici.

## 4. Tagli della prof: inizio e fine di ogni pezzo (tutti su frase intera)
| Pezzo | Inizio (min) | Fine (min) | Prime parole | Ultime parole | Frase finita |
|---|---|---|---|---|---|
| D0 | 0:01 | 2:48 | Passiamo adesso agli alimenti di origine | Um a utilizzare appunto nella nella nostra nutrizione. | sì |
| D1a | 2:48 | 6:33 | Innanzitutto abbiamo il tessuto muscolare. Cos'è | mioglobina presente all'interno possiamo appunto fare questa classificazione. | sì |
| D1b | 6:34 | 10:43 | Passiamo adesso a come effettivamente noi | risultano essere ehm indicate proprio all'alimentazione del dell'uomo. | sì |
| D2a | 10:45 | 16:36 | Passiamo quindi alle diverse classificazioni che | quelle nere a quella che è la selvaggina. | sì |
| D2b | 16:37 | 22:42 | Passiamo adesso ai tagli di carne. | aiuta a tutelare appunto la salute stessa dell'uomo. | sì |
| D3a | 22:43 | 27:06 | Innanzitutto dobbiamo sapere che la conservazione | della conservazione nella carne e il glutammato monosodico. | sì |
| D3b | 27:06 | 34:58 | Passiamo adesso ai prodotti di salumeria. | un esempio, può essere il colatello di zibello. | sì |
| D3c | 35:00 | 39:49 | Passiamo adesso alla carne processata. Cosa | per evitare. di andare incontro a determinate malattie. | sì |
| D4a | 39:51 | 43:39 | Quindi passiamo adesso alla parte nutrizionale. | benessere effettivo sotto tutti i punti di vista. | sì |
| D4b | 43:40 | 47:33 | Come possiamo però essere certi di | ambientali molto importanti poi per la nostra sopravvivenza. | sì |
| D5a | 47:33 | 53:09 | Passiamo quindi adesso ai prodotti ittici. | nostro benessere e soprattutto per la nostra sopravvivenza. | sì |
| D5b | 53:09 | 56:58 | Nel momento in cui diciamo dobbiamo | o non utile alla proliferazione degli agenti patogeni. | sì |
| D6a | 57:02 | 62:45 | Nel momento in cui ci spostiamo | possono essere sottoposto appunto ai nostri prodotti ittici. | sì |
| D6b | 62:49 | 64:54 | Avendo descritto, diciamo, più nello specifico | un esempio possono essere le pannocchie di mare. | sì |

I pezzi della prof sono 14 (D0–D6b) e finiscono tutti su una frase intera. L’audio dei pezzi è scelto tra le pause. Le parole non sono cambiate: tolti solo i riempitivi («ehm», «um») e un frammento a vuoto («Adesso ehm», 2,2 s a 62:46).
**Tagli proposti per Sara**: nessuna parte della prof è stata tagliata oltre ai riempitivi; i passaggi che potrebbero essere accorciati (introduzione sul consumo di carne nella storia, circa 3 minuti) sono lasciati interi. Decide Sara.

## 5. Immagini e fonti
- Acquerelli (12 + 4): generati dalla master con `immagini.json`, stile figurino, mai tagliati.
- Immagini della prof (dal suo PDF): muscolo, macello, SEUROP, tagli (vedi punto 9 della sezione 2).
- Nessuna foto di persone reali; nessuna immagine presa dal web.

## 6. Voce della prof: controllo del timbro (rapporto tra acuti > 4 kHz e voce > 100 Hz, in dB, sull’originale e nel video finale)
| Pezzo | Originale | Finale |
|---|---|---|
| D0 | -15.3 | -15.9 |
| D1a | -14.9 | -15.4 |
| D1b | -14.5 | -15.3 |
| D2a | -16.6 | -16.8 |
| D2b | -16.6 | -16.8 |
| D3a | -17.3 | -17.5 |
| D3b | -13.7 | -14.6 |
| D3c | -16.2 | -16.6 |
| D4a | -17.1 | -17.5 |
| D4b | -17.9 | -18.4 |
| D5a | -13.8 | -14.5 |
| D5b | -13.2 | -13.4 |
| D6a | -17.3 | -18.1 |
| D6b | -16.5 | -16.9 |

Tutti i pezzi sono tra −9 e −20 dB (limiti della regola); la differenza tra originale e finale è al massimo 0,9 dB.

## 7. Cosa è stato verificato e cosa NO
**Verificato (con misure):** formato, fotogrammi, peso, volume e picco del file finale (controllo rapido, ESITO OK per entrambe le Parti), pause mute > 2,5 s (nessuna), scatto del jingle del quiz a +0,5 s con scarto +0,002 s (tutti i quiz), pagine in piè di pagina (solo materia e «Pagina N»), schede scure a tutto schermo, nome del docente solo nella fascia gialla, foglio dei fotogrammi guardato, fine dei pezzi della prof su frase intera (tabella 4), timbro (tabella 6), mappe con legenda BES costruite ramo per ramo con voce Kore.
**Non verificato (o solo in parte):** pronuncia delle voci con nomi stranieri (nessun ascolto umano); sincronia delle labbra misurata a 0,04 s (i pezzi della prof sono estratti dal video originale e l’audio resta agganciato al video; non ho rifatto una misura numerica del sincrono); bordo giallo delle card entro ±1 s su tutte le frasi (misurato a campione, vedi `controllo_10punti.md`); nessun fermo immagine di 1 s del docente (il tondo è un video continuo; non misurato fotogramma per fotogramma); sottotitoli: testo della prof da trascrizione automatica corretta con le parole del PDF (può avere piccoli errori); dispensa: testo invisibile da OCR (può avere piccoli errori, il testo visibile è identico al video).
