# Controllo finale 29/12 · videolezioni Centro Studi Telesio

Sei la chat di controllo della master. Italiano, frasi brevi. **Non correggi niente**: controlli e scrivi gli esiti. Non tocchi pagine, Vimeo, rami di consegna.

## Dove sono le cose (cambiato il 29/12)
- Il repository `zagavre-ai/Lezioni` è **pieno**: si legge soltanto, non si scrive più.
- Repository nuovo: **`zagavre-ai/videolezioni`** (aggiungilo alla sessione con accesso in scrittura).
- Pagine: ramo `gh-pages` di `zagavre-ai/videolezioni`, cartella `videolezioni/<tag>-pN/index.html` (in `var CFG=` ci sono `vimeo`, `dur`, `stops`; in `var QZ=` quiz e verifica; in `var CT=` i compiti, `ap`). Sito: `https://zagavre-ai.github.io/videolezioni/videolezioni/<tag>-pN/?rev=1` (senza `?rev=1` la pagina dice «Lezione in preparazione»: è voluto).
- Consegne: ramo `revisione-<tag>`. Per le lezioni consegnate fino al 29/12 mattina è su **Lezioni**; per Alimentazione 5 e Storia V 4 Parte 3 è su **videolezioni**.
- Regole: `CLAUDE.md` e `kit/REGOLE.md` su `main` di Lezioni. Esiti di ieri: ramo `controlli-28-12` di Lezioni, `esiti/A.md B.md B2.md B3.md C.md C2.md`.
- Scrivi gli esiti sul ramo **`controlli-29-12` di videolezioni**, file `esiti/D.md`. Commit a nome di Sara Zagarese, senza firma. **Pusha dopo ogni lezione.**

## Blocco 1 · controllo completo (priorità)
1. `alb-cucina-III-IV-lez10` (2 Parti) · mai controllata. Nota: la Parte 1 dura 92 min, pubblicata così per decisione della master: non è un difetto da segnalare.
2. `alb-alimentazione-III-IV-lez05` (2 Parti) · nuova, consegnata oggi.
3. `storia-V-lez04` (3 Parti) · Parte 2 e Parte 3 corrette oggi (pillola della Parte 2 a 3 punti, quiz 6 nuovo, ripasso SP3_3 rifatto nella Parte 3).

Per ognuna, su ogni Parte, sull'ultimo `_vN` della consegna:
- sha256 dei pezzi; `python3 kit/tools/controllo_rapido.py VIDEO.mp4 "Titolo esatto"` con **ESITO OK**; **guarda** il foglio dei fotogrammi;
- durata del video = `CFG.dur` della pagina (scarto ≤ 1 s);
- ogni sosta: fotogrammi a `stop.t` e `stop.t + 2` devono cadere sulla scheda Quiz o Verifica del numero giusto; `top` all'inizio del titolo dell'argomento;
- **quiz e verifica in pagina** (`QZ`): 5 domande per quiz, una sola risposta giusta, risposta giusta coerente con quello che dice il docente; verifica finale presente nell'ultima Parte, soglia 80%; **nessuna risposta svelata nel video**;
- **compiti**: `CT.ap` dell'ultima Parte uguale, parola per parola, a `compiti.json` della consegna; nel video intro «Compiti», voce Kore, compiti uno alla volta, riga finale «Svolgi i compiti qui sotto e premi Consegna…»;
- regole blindate del CLAUDE.md §11: card intere ≥ 28–30 px, max 3 per slide, mappe del docente con colori BES e legenda, mappe ≥ 34 px, schede blu a tutto schermo, piè di pagina solo materia e «Pagina N», nome del docente mai nelle animazioni, nessuna pausa muta > 2,5 s, nessun riquadro del docente nell'introduzione, immagini **mai deformate** (oltre 3% = BLOCCANTE), nessun numero di lezione, sigla finale con avviso dei diritti;
- tagli del docente: nessun taglio a metà frase (controlla almeno 10 fini di pezzo sulla trascrizione).

## Blocco 2 · ricontrollo delle 74 lezioni corrette dopo il 28/12
Sono le lezioni che ieri avevano un BLOCCANTE (elenco qui sotto, con il file di esiti dove è descritto il difetto). Sono state corrette, ricaricate su Vimeo e la pagina è stata aggiornata, ma **nessun agente separato le ha ricontrollate**.

Per ognuna, controllo **leggero** (non riscaricare tutto il video se non serve):
1. leggi il difetto in `esiti/<file>.md` e verifica, sui fotogrammi del minuto indicato della versione consegnata (ultimo `_vN`), che **non ci sia più**;
2. la pagina punta al video giusto: `CFG.vimeo` = video caricato dopo la correzione (data Vimeo 28/12 o 29/12), `CFG.dur` = durata del video;
3. le soste cadono sulle schede (almeno la prima e l'ultima sosta di ogni Parte, con i fotogrammi);
4. compiti presenti nell'ultima Parte (`CT.ap` non vuoto quando `compiti.json` ha esercizi);
5. foglio dei fotogrammi della consegna guardato: niente di nuovo rotto.

Esito per lezione: **OK** (difetto chiuso, niente di nuovo) / **MIGLIORIE** / **BLOCCANTE** (difetto ancora lì o difetto nuovo, con minuto e fotogramma).

## Formato degli esiti
Una riga per lezione:
`### <Materia> · Lez. N · <Titolo> · ESITO: OK | MIGLIORIE | BLOCCANTE`
poi «Verificato», «Non verificato», «Difetti» (con minuto). Il rapporto dice cosa è stato verificato **e cosa no**.

## Tempi e consumo
- Blocco 1 entro 2 ore; Blocco 2 a seguire, a gruppi in parallelo con agenti leggeri (fogli dei fotogrammi, json, pagine; non rifare montaggi).
- Non leggere file grandi interi: `head`, `grep`, `tail`.
- Alla fine scrivi alla master in chat: quante OK, MIGLIORIE, BLOCCANTI.

## Elenco Blocco 2
| tag | lezione | esiti | difetto di ieri |
|---|---|---|---|
| alb-alimentazione-III-IV-lez01 | Alimentazione 1 | esiti/C2.md | (vedi esiti/C2.md) |
| alb-alimentazione-III-IV-lez10 | Alimentazione 10 | esiti/C2.md | (vedi esiti/C2.md) |
| alb-alimentazione-III-IV-lez11 | Alimentazione 11 | esiti/C2.md | (vedi esiti/C2.md) |
| alb-alimentazione-III-IV-lez12 | Alimentazione 12 | esiti/C2.md | (vedi esiti/C2.md) |
| alb-alimentazione-III-IV-lez16 | Alimentazione 16 | esiti/C2.md | (vedi esiti/C2.md) |
| alb-alimentazione-III-IV-lez03 | Alimentazione 3 | esiti/C2.md | (vedi esiti/C2.md) |
| alb-alimentazione-III-IV-lez04 | Alimentazione 4 | esiti/C2.md | (vedi esiti/C2.md) |
| alb-alimentazione-III-IV-lez08 | Alimentazione 8 | esiti/C2.md | (vedi esiti/C2.md) |
| moda-chimica-III-IV-lez11 | Chimica 11 | esiti/B.md | [BLOCCANTE] Parte 1, 0:20–1:00 — Nella copertina, al posto dell'illustrazione, c'è il segnaposto con la scritta «acquerello in arrivo: IMG_COPERTINA» (nome di f |
| moda-chimica-III-IV-lez05 | Chimica 5 | esiti/B.md | [BLOCCANTE] Parte 1, 5:00–6:40 (e dopo ogni quiz: 25:00 circa, 42:42–43:20) — nel video compaiono le risposte del quiz: spunta ✓, opzione evidenziata in verde e; [BLOCCANTE] Parte 2, dopo le soste Q4–Q7 (es. 35:40 Q3, 43:49, 44:28 Q5) — stesso difetto: risposta corretta con ✓ e spiegazione mostrate  |
| alb-cucina-III-IV-lez01 | Cucina 1 | esiti/C.md | Voce V_VERIFICA: il rapporto dice «quindici domande» (il test ne ha 14) e che va rigenerata; non posso sapere se è stata rigenerata. Se è ancora quella, la veri |
| alb-cucina-III-IV-lez02 | Cucina 2 | esiti/C.md | (vedi esiti/C.md) |
| alb-cucina-III-IV-lez03 | Cucina 3 | esiti/C.md | (vedi esiti/C.md) |
| alb-cucina-III-IV-lez04 | Cucina 4 | esiti/C.md | (vedi esiti/C.md) |
| alb-cucina-III-IV-lez08 | Cucina 8 | esiti/C.md | (vedi esiti/C.md) |
| moda-economia-III-IV-lez01 | Economia 1 | esiti/B2.md | [BLOCCANTE] Parte 2, 17:08–17:53 (mappa «Come funzionano i contratti e i mercati?», frame a 17:32) — le caselle in basso escono dallo schermo: «Essenziali/Acces; [BLOCCANTE] Parte 2, 37:38–38:12 (mappa «Come si usano i grafici e i calcoli?») — stesso difetto: le caselle in basso sono tagliate e si s |
| moda-economia-III-IV-lez03 | Economia 3 | esiti/B2.md | [BLOCCANTE] Parte 1 e 2, tutta la lezione (es. P1 2:00, 15:00, 23:20; P2 3:20, 16:40, 30:00) — nel tondo il viso della prof sta nella metà bassa con il mento ta |
| moda-economia-III-IV-lez04 | Economia 4 | esiti/B2.md | [BLOCCANTE] Parte 1, 14:35 (e 24:35, 31:40, 38:45, ultima domanda a fine Parte) — nelle schede dei quiz compare la risposta corretta con spunta «✓» e le altre o; [BLOCCANTE] Parte 2, 12:30, 19:35, 28:45 (quiz Q7–Q9) e verifica a 34:10, 36:00 circa e a fine verifica (domanda 8, ~37:30) — spunta «✓» s |
| moda-economia-III-IV-lez06 | Economia 6 | esiti/B2.md | [BLOCCANTE] Parte 1, 39:25–fine Lo sapevi (circa 39:25–40:00) — sull'approfondimento «Prezzo e posizionamento nella moda» due etichette gialle si sovrappongono:; [BLOCCANTE, dubbio] Parte 1, 4:26 / 10:06 / 20:58 / 32:30 / 39:05 e Parte 2, 3:41 / 11:10 / 19:12 / 23:19 / 31:55 (giunture docente→approf |
| moda-economia-III-IV-lez07 | Economia 7 | esiti/B2.md | [BLOCCANTE] Parte 1, 55:00–56:20 (ripasso finale «Argomento per argomento») — mostra solo 5 argomenti su 6 (manca il web marketing mix); la quinta card esce in  |
| moda-economia-III-IV-lez08 | Economia 8 | esiti/B2.md | [BLOCCANTE] Parte 1, 55:57–56:54 (ripasso finale «Tutta la lezione, argomento per argomento») — la scheda ha 7 card ma ne entrano 5: la sesta (YouTube, LinkedIn |
| moda-ideazione-III-IV-lez10 | Ideazione 10 | esiti/B2.md | [BLOCCANTE] Parte 2, 59:59–60:45 — i compiti 3, 4 e 5 non compaiono sullo schermo: resta una scheda bianca con la sola scritta «Terzo compito.» per circa 46 s f; [BLOCCANTE] Parte 2, 0:16–1:08 — spiegone con titoli e immagini sfasati rispetto alla voce: «La civiltà cinese» con il testo sull'India (0 |
| moda-ideazione-III-IV-lez11 | Ideazione 11 | esiti/B2.md | [BLOCCANTE] Parte 1, 0:35–circa 0:50 — sulla copertina, con il tondo della docente, resta visibile il riquadro grigio con la scritta «SEGNAPOSTO IMG_COPERTINA»  |
| moda-ideazione-III-IV-lez12 | Ideazione 12 | esiti/B2.md | [BLOCCANTE] Parte 1, 16:40 · 35:25 · 49:10 (e tutte le domande dei quiz Q1-Q3) — nel video compaiono la risposta evidenziata in verde/giallo e la scritta «✓ Ris; [BLOCCANTE] Parte 2, 12:55–14:30 (quiz Q4), 29:10–30:30 (Q5) e 32:55–38:00 (verifica di sbarramento, tutte le 13 domande) — stesso difetto |
| moda-ideazione-III-IV-lez14 | Ideazione 14 | esiti/B2.md | [BLOCCANTE] Parte 1, 23:05–23:08 (1385,8–1388,2 s) e 23:25–23:34 (1405,3–1413,8 s) — il tondo della prof mostra per 2,4 s e per 8,5 s un dipinto fermo (framment |
| moda-ideazione-III-IV-lez16 | Ideazione 16 | esiti/B2.md | [BLOCCANTE] Parte 1, circa 49:50–50:20 (mappa «Influenze europee sul costume italiano») — nel riquadro «Stile olandese» l'elenco esce dal box: «Marsina lunga…» ; [BLOCCANTE] Parte 1, 54:03–57:00 (Compiti, 5 esercizi) — i compiti trattano il Cinquecento (corte francese, verdugale, lanzichenecchi, Car |
| moda-ideazione-III-IV-lez17 | Ideazione 17 | esiti/B2.md | [BLOCCANTE] Parte 1, 15:33–16:30 (Quiz 1; stesso schema nei Quiz 2–5: 24:10, 36:10, 48:20, 53:50–55:00 circa) — dopo la sosta il video mostra le risposte: opzio; [BLOCCANTE] Parte 1, 56:40–59:30 — la verifica di sbarramento (7 domande) mostra la risposta giusta evidenziata in verde e «✓ Risposta cor |
| moda-ideazione-III-IV-lez19 | Ideazione 19 | esiti/B2.md | [BLOCCANTE – dubbio] Parte 1, 0:28 — l'introduzione della prof inizia con «aver trattato quindi l'evoluzione…» (vtt cue 1, voce che parte a ~28,7 s): sembra una; [BLOCCANTE – dubbio] Parte 1, 0:55 — il primo pezzo sui popoli islamici inizia con «con quella che è la storia dei popoli islamici» (vtt c |
| moda-ideazione-III-IV-lez03 | Ideazione 3 | esiti/B2.md | [BLOCCANTE] Parte 1, 45:25–46:15 (glossario, pagine con Hoshen/Abnet e Sarmat/Kalathos) — la lista scende oltre il bordo: la riga evidenziata di «Abnet» (≈45:34 |
| moda-ideazione-III-IV-lez07 | Ideazione 7 | esiti/B2.md | [BLOCCANTE] Parte 1, 62:27–62:30 (3747,3–3749,8) — la voce dei compiti è troncata dalla fine del video: il compito 5 (voce attiva fino all'ultimo fotogramma, RM; [BLOCCANTE] Parte 1, 61:37–62:29 — compiti fuori sincrono schermo/voce: lo schermo è avanti di un compito rispetto alla voce (alle 61:45 l |
| moda-laboratori-III-IV-lez11 | Laboratori 11 | esiti/B.md | [BLOCCANTE] Parte 1, 13:00 circa (quiz Q2, argomento 2) — dopo la sosta il video mostra «✓ Risposta giusta: A» con la risposta evidenziata in giallo. Stesso sch |
| moda-laboratori-III-IV-lez15 | Laboratori 15 | esiti/B.md | [BLOCCANTE] Parte 1, 14:00 (Q1, domanda 1) — nel video la risposta giusta è evidenziata in verde e le altre sono attenuate («Il quantitativo di capi da tagliare |
| moda-laboratori-III-IV-lez16 | Laboratori 16 | esiti/B.md | [BLOCCANTE] Parte 1, 15:00 — nel video la scheda della domanda 2 del quiz mostra la risposta giusta evidenziata in verde (B «Circa 3 mm») e le altre attenuate: ; [BLOCCANTE] Parte 2, 34:28 — verifica, domanda 3: la risposta giusta «1,5 cm» è evidenziata in verde (le altre attenuate).; [BLOCCANTE] Pa |
| moda-laboratori-III-IV-lez02 | Laboratori 2 | esiti/B.md | [BLOCCANTE, dubbio da misurare] Parte 1, 21:51–23:00 e 27:33–28:30 (anche 29:27) — card molto lunghe (12–16 righe) con testo visibilmente più piccolo delle altr |
| moda-laboratori-III-IV-lez04 | Laboratori 4 | esiti/B.md | [BLOCCANTE] Parte 1, 44:53 — in fondo c'è la scheda «Verifica finale» (il rapporto dice 10 domande a fine Parte 1), ma in CFG.stops e in QZ.json della Parte 1 n |
| moda-laboratori-III-IV-lez5 | Laboratori 5 | esiti/B.md | [BLOCCANTE] Parte 2, intera durata — la pagina ha dur 1932.83 s, il video 1976.28 s: scarto −43,45 s (limite 1 s). Il CFG sembra fermo alla versione vecchia (ra |
| moda-laboratori-III-IV-lez07 | Laboratori 7 | esiti/B.md | [BLOCCANTE] Parte 1, 7:00 circa (Q1_2; stessa cosa in tutte le schede quiz) — nel video compare la risposta giusta: opzione in verde e scritta «Risposta giusta:; [BLOCCANTE] Parte 2, 44:00, 46:44, 47:29 (quiz e verifica) — stessa cosa: opzione verde e «Risposta giusta: B» sulla scheda Q5_5 e sulle d |
| moda-laboratori-III-IV-lez09 | Laboratori 9 | esiti/B.md | [BLOCCANTE] Parte 1, 14:14 — nella scheda quiz dell'argomento 1 compaiono la risposta evidenziata e la riga «Risposta giusta: …».; [BLOCCANTE] Parte 1, 34:57 — stessa cosa nel quiz dell'argomento 2 (risposta evidenziata + «Risposta giusta»).; [BLOCCANTE] Parte 1, 46:00 e 56:00 — stessa cosa nei quiz |
| letteratura-V-lez12 | Letteratura V 12 | esiti/A.md | [P1 intero video] BLOCCANTE · durata del video Vimeo 3328,2 s (55:28) diversa da quella della pagina 3398,2 s (56:38): mancano circa 70 s (dur_uguale = False). ; [P1 10:29, 18:57, 28:52, 40:19] BLOCCANTE · le soste Q1–Q4 cadono su una slide con il docente (arg. 2 «La nuova narrativa…», arg. 3 «Marce |
| letteratura-V-lez13 | Letteratura V 13 | esiti/A.md | [P2 54:36–54:38] BLOCCANTE · i compiti non sono nel video: dopo la sigla finale (54:30) compare solo la scheda «I compiti della lezione – Rispondi e premi «Cons |
| letteratura-V-lez14 | Letteratura V 14 | esiti/A.md | [P2 42:12–43:34] BLOCCANTE · la mappa del professore non rispetta il modello: sfondo blu scuro con riquadri scuri e testo chiaro (non pastello pesca/celeste/pag |
| letteratura-V-lez16 | Letteratura V 16 | esiti/A.md | [P1 53:30–55:05] BLOCCANTE · scheda muta di 94,6 s (controllo rapido, struttura.json 3210 s, 95 s): l'intro «Compiti» («Per la prossima volta») e i 4 compiti sc |
| letteratura-V-lez18 | Letteratura V 18 | esiti/A.md | [P1 49:49–49:58] BLOCCANTE · i compiti non sono nel video: dopo la sigla finale (49:42) compaiono solo «I compiti della lezione – Rispondi · premi Consegna» (49 |
| letteratura-V-lez19 | Letteratura V 19 | esiti/A.md | [P1 50:18–50:20] BLOCCANTE · i compiti non sono nel video: dopo la sigla finale (50:12) compare solo la scheda su fondo bianco «Quattro compiti – Svolgili nella |
| letteratura-V-lez20 | Letteratura V 20 | esiti/A.md | [P1 47:38–47:46] BLOCCANTE · i compiti non sono nel video: dopo la sigla finale (47:31) compare «I compiti della lezione – 4 domande aperte» in dissolvenza (47: |
| letteratura-V-lez23 | Letteratura V 23 | esiti/A.md | [P1 45:52, 46:36, 47:16, 48:05] BLOCCANTE · le 4 mappe del professore hanno ciascuna una pausa muta di 6,0 / 6,0 / 5,4 / 5,3 s (schede mute oltre 5 s; la regola |
| letteratura-V-lez25 | Letteratura V 25 | esiti/A.md | [P1 38:37–39:38] BLOCCANTE · pausa muta di 60,7 s: le schede dei compiti (compito 1 di 4 … 4 di 4 e «Svolgi i compiti qui sotto e premi Consegna…») restano sull |
| letteratura-V-lez05 | Letteratura V 5 | esiti/A.md | [P1 21:00, 23:29, 25:57, 40:47, 43:15, 45:44, 48:12, 50:40, 53:09] BLOCCANTE · le pagine antologiche del docente (T3 Rosso Malpelo, T5, T8, T12, T9 La roba, T10 |
| letteratura-V-lez07 | Letteratura V 7 | esiti/A.md | [P1 50:09–51:22] BLOCCANTE · pausa muta di 73,2 s (controllo rapido: ERRORI) per tutta la sezione «Compiti del docente»: i 4 compiti + «Consegna» scorrono sullo |
| letteratura-V-lez08 | Letteratura V 8 | esiti/A.md | [P2 15:11, 16:37, 18:04, 20:58, 22:25, 23:51] BLOCCANTE · pagine antologiche del docente (T6 La sera fiesolana, T7 La pioggia nel pineto) mostrate come immagine |
| letteratura-V-lez09 | Letteratura V 9 | esiti/A.md | [P1 51:07 (6,2 s), 51:36 (5,9 s)] BLOCCANTE · due pause mute oltre 5 s sulle mappe del docente (mappa 1 e 2 di 3 ferme senza voce); altre 4,9 s a 52:08 (mappa 3; [P1 53:22] BLOCCANTE (da verificare) · dopo «Fine della prima parte» compare una scheda «Verifica finale» («Rispondi alle domande: per con |
| psicologia-I-II-lez02 | Psicologia 2 | esiti/A.md | [P2 0:20-1:30] BLOCCANTE · Spiegone d'apertura della Parte 2 («Ripasso della parte precedente»): titolo e sottotitolo si sovrappongono, più titoli di argomenti  |
| psicologia-I-II-lez03 | Psicologia 3 | esiti/A.md | [P1 3:28-52:05, tutte le slide del docente] BLOCCANTE · Testo delle card minuscolo: stima ~10-14 px a 1080p (verificato con ingrandimento a 3:28: una riga di te; [P1 49:46, 52:05] BLOCCANTE (stesso difetto) · «Ricapitolando» e ripasso finale con testo delle card illeggibile. |
| scienze-umane-III-V-lez14 | Scienze umane 14 | esiti/A.md | [P1 6:00] BLOCCANTE · pausa muta di 5,8 s sulla mappa «Che cos'è l'industria culturale?» (oltre 5 s; il controllo rapido la segnala).; [P1 29:28] BLOCCANTE · pausa muta di 5,8 s sulla mappa «Come si sviluppano la società e la cultura di massa?» (oltre 5 s). |
| scienze-umane-III-V-lez17 | Scienze umane 17 | esiti/A.md | [P1 38:16–39:48] BLOCCANTE · compiti sbagliati/incompleti sullo schermo: in 8 fotogrammi consecutivi (38:16, 38:31, 38:46, 39:01, 39:11, 39:21, 39:31, 39:41, e  |
| storia-III-lez20 | Storia III 20 | esiti/A.md | [P2 28:46] BLOCCANTE · nella verifica di sbarramento mostrata nel video la risposta esatta compare evidenziata in verde con la spunta e la scritta «giusta» (dom |
| storia-III-lez04 | Storia III 4 | esiti/A.md | [P1 60:13 (verifica, domanda 2 di 10)] BLOCCANTE · nella verifica di sbarramento mostrata nel video la risposta corretta è segnata: «C · Il Regno dei Fatimidi ✓ |
| storia-III-lez09 | Storia III 9 | esiti/A.md | [P2 28:20] BLOCCANTE · Nella verifica di sbarramento, dopo la sosta VF, la domanda 4 di 10 mostra la risposta giusta segnata («Giovanna d'Arco ✓ giusta», le alt; [P2 30:03-30:40] BLOCCANTE · Dopo la domanda 10 (29:58) due fotogrammi a 15 s di distanza (30:13 e 30:28) mostrano una scheda blu scura co |
| storia-V-lez18 | Storia V 18 | esiti/A.md | [P1 48:33, 48:48] BLOCCANTE · nel video compaiono slide-quiz con «Risposta corretta · D» e «Risposta corretta · B» (+ riquadro «Perché»), cioè domande e soluzio; [P2 51:36, 54:07, 56:39] BLOCCANTE · stesso difetto: «Domanda 5 di 5» (51:36) e della Verifica finale («Domanda 2 di 10» 54:07, «Domanda 7 |
| storia-V-lez21 | Storia V 21 | esiti/A.md | [P2 47:25–52:00, es. 48:54] BLOCCANTE · dopo la sosta della Verifica di sbarramento (47:25) il video continua per ~4–5 min con le 10 domande della verifica (str |
| storia-V-lez04 | Storia V 4 | esiti/A.md | [P2 29:54-37:59 e P3 9:27-13:40] BLOCCANTE (da confermare con la trascrizione) · L'argomento 6 «La guerra totale e il coinvolgimento della società» è spezzato f |
| storia-V-lez05 | Storia V 5 | esiti/A.md | [P2 0:45-1:25] BLOCCANTE (mappa illeggibile) · Nello spiegone della Parte 2 la mappa del docente «Come avviene la rivoluzione di febbraio?» è solo una miniatura |
| storia-V-lez06 | Storia V 6 | esiti/A.md | [P1 3:15-47:00, tutte le slide dei 8 argomenti] BLOCCANTE · Testo delle slide troppo piccolo: le card sono visibilmente più piccole che nelle lez. 1-5 (circa il |
| storia-V-lez07 | Storia V 7 | esiti/A.md | [P1 27:45] BLOCCANTE (da confermare) · la mappa «Qual è la situazione economica e sociale degli Stati Uniti dopo la guerra?» (centro «I ruggenti anni Venti», cr |
| storia-V-lez09 | Storia V 9 | esiti/A.md | [P2 48:22-49:54] BLOCCANTE · dopo la sosta VF (48:21, scheda «Verifica finale» corretta) il video continua per ~92 s con schede mute «Verifica finale · Domanda  |
| storia-arte-V-lez03 | Storia dell'arte V 3 | esiti/A.md | [P1 39:52-41:44] BLOCCANTE · la slide intitolata «La Mole Antonelliana» (e la parola chiave «Mole Antonelliana») mostra la foto di un palazzo neogotico rosa con |
| storia-arte-V-lez05 | Storia dell'arte V 5 | esiti/A.md | [P1 audio] BLOCCANTE (al limite) · il controllo rapido dà ESITO «DA CORREGGERE»: picco −0,5 dBTP contro il massimo −1 dBTP (LUFS −16,0 in regola). Scarto di sol |
| storia-arte-V-lez06 | Storia dell'arte V 6 | esiti/A.md | [P1 intero] BLOCCANTE · durata del video Vimeo (3505,6 s = 58:25) diversa dalla pagina (3332,5 s = 55:32): +173 s. Le soste non cadono più sulle schede giuste (; [P1 11:03, 20:30] BLOCCANTE · le soste Q1 e Q2 cadono sulla scheda «PILLOLA DI RIPASSO» (Il contesto; Francia e Belgio), non sulla scheda  |
| storia-arte-V-lez07 | Storia dell'arte V 7 | esiti/A.md | [P1 intero] BLOCCANTE · durata del video Vimeo (3339,7 s = 55:40) diversa dalla pagina (3201,8 s = 53:22): +138 s. Video e pagina non sono la stessa versione e ; [P1 8:51, 17:27, 22:44] BLOCCANTE · le soste Q1, Q2, Q3 cadono sulla scheda «PILLOLA DI RIPASSO» (Il nuovo volto di Parigi; Matisse e i Fa |
| moda-tecnologie-III-lez01 | Tecnologie 1 | esiti/B.md | [BLOCCANTE] Parti 1, 2, 3, tutte le schede quiz — nel video compare la risposta: al termine di ogni domanda la risposta corretta si colora di verde, con «✓ Risp; [BLOCCANTE] Parti 1, 2, 3 — schede quiz mute oltre 5 s: 6,0–6,5 s su ogni domanda (P1: 28 pause, es. 9:05, 9:47, 10:24, 11:12, 12:05, 24:2 |
| moda-tecnologie-III-lez03 | Tecnologie 3 | esiti/B.md | [BLOCCANTE] Parte 1, sosta Q1 a 10:43 (643,87 s) — la sosta cade sulla mappa 1 mentre si costruisce, non sulla scheda Quiz. Il quiz vero è a 11:52 circa.; [BLOCCANTE] Parte 1, sosta Q2 a 21:21 — cade su «Approfondimento · I filatoi», non sul Quiz (nel video il Quiz 2 è a circa 22:30).; [BLOCCANTE] P |
| moda-tecnologie-III-lez04 | Tecnologie 4 | esiti/B.md | [BLOCCANTE] Parte 1, tutto il video — Durata pagina (CFG.dur 1997,7 s) più corta del video (2117 s): scarto −119 s, oltre il limite di 1 s. Le soste dei quiz no; [BLOCCANTE] Parte 2, tutto il video — Durata pagina (2552,6 s) più corta del video (2726,6 s): scarto −174 s. Soste fuori posto: Q5 (9:49) |
| moda-tecnologie-III-lez06 | Tecnologie 6 | esiti/B.md | [BLOCCANTE] Parte 1, 11:00 e 44:16 (domande 2 e 5 dell'argomento 1 e 4) — nel video compare la risposta giusta evidenziata in verde con la spunta e la spiegazio; [BLOCCANTE] Parte 2, 26:00, 40:00, 48:22 e 49:37 — stessa cosa: risposta giusta evidenziata e spunta con spiegazione (quiz argomenti 6 e 7 |
| moda-tecnologie-III-lez07 | Tecnologie 7 | esiti/B.md | [BLOCCANTE] Parte 1, 15:03 (Q2, t=903,5 s) — la sosta del quiz cade sulla mappa, non sulla scheda «Quiz 2». CFG.dur della pagina è 2441,07 s contro 2539,93 s de; [BLOCCANTE] Parte 1, 26:11 (Q3, t=1570,7 s) — la sosta cade sull'approfondimento «Sai perché il lino un tempo si candeggiava sul prato?».  |