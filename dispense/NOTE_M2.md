# NOTE M2 · correzioni allo strumento sulle Parti di Storia V, Storia III, Scienze umane

Difetti trovati sulla prima Parte (Scienze umane lez01) e corretti nella copia di M2 di `dispensa_mazzotti.py`
(stesso file, tre punti segnati con «M2»). Valgono anche per le altre materie: M1 può riprenderli.

1. **Mappe a metà nella dispensa e mappa doppia nel PDF MAPPE.** L'OCR a volte attacca le parole della legenda
   («concettocentrale»), così un fotogramma di mappa preso in un pezzo D/A restava una pagina della dispensa
   (mappa costruita a metà) e spezzava la serie: nel PDF MAPPE la stessa mappa compariva due volte (a metà e intera).
   Ora la legenda si riconosce anche senza spazi (`concettocentrale`, oppure `dateesequenze` + `esempieopere`).
2. **Fascia grigia dove c'era il docente (slide bianche).** Il riempimento sfumava dal bordo sinistro, che cade
   sull'alone della card accesa o sull'ombra: restava una fascia grigia sotto l'area del riquadro. Ora, se il fondo
   a destra è bianco, la riga si riempie di bianco puro.
3. **Pillola (scheda scura), riga in corso in giallo:** il testo giallo veniva preso per un evidenziatore e
   «svuotato» (lettere cave, rettangoli bianchi su alcune sillabe). Ora su scheda scura il testo giallo non è un
   evidenziatore (soglia di riempimento 0,6) e diventa bianco come le altre righe.

4. **Docente non tolto (Scienze umane lez02):** sotto la fascia gialla c'era altro giallo (bordo della card accesa,
   parole chiave) e il riconoscimento della fascia falliva; poi `card_uguali` rendeva grigia la fascia e il docente
   restava nella pagina (con nome e volto). Ora il riquadro si cerca sul fotogramma originale PRIMA di togliere il
   giallo, e se il primo criterio fallisce la fascia è il blocco più alto di righe con almeno 150 px gialli.
5. **Card larghe tagliate:** in alcune Parti le card arrivano fino a x≈1410; il riempimento cominciava a x=1394 e
   tagliava il loro bordo destro. Ora il riempimento comincia dopo il bordo della card (se c'è).
6. **Mappe a metà o con un riquadro ancora giallo nel PDF MAPPE:** i pezzi M della timeline a volte finiscono
   prima che la mappa sia intera. Ora per ogni mappa si cercano, attorno al suo tempo, i fotogrammi con la stessa
   domanda in alto e si prende quello con più riquadri pastello e meno giallo pieno; se il giallo resta fino alla
   dissolvenza, si usa il fotogramma della dissolvenza riportato alla luminosità piena (colore vero del riquadro).
   Poi si tolgono le mappe rimaste doppie.

7. **Pagine sbiadite su scheda scura** (dissolvenza verso il blu, es. glossario): non venivano riconosciute né
   dallo strumento né dal controllo. Ora sono «sbiadita» se la parte centrale è scura e non ha testo chiaro
   (99,9° percentile della luminosità sotto 140); il controllo di M2 le segnala come SBIADITA.
8. **Fotogrammi in dissolvenza incrociata** (copertina mezza trasparente col docente, pagina di quiz sopra il
   ripasso, mappa mescolata a una slide): ora ogni fotogramma scelto si confronta con quello 0,4 s dopo; se cambia
   si prova un secondo vicino (per la copertina fino a +6 s). Una pagina che dopo la pulizia contiene ancora
   «Prof.» o «Mazzotti» è un passaggio e si scarta (salvo copertina e titoli, che restano al controllo).
9. **Copertina presa a metà animazione** (riquadro «Argomenti» vuoto, Storia V): se una delle pagine subito dopo
   è la stessa copertina completa, si usa quella. **Scheda del quiz** («5 domande · per continuare almeno l'80%»)
   ora si scarta anche quando l'OCR attacca le parole.
10. Il confronto «stessa mappa» guarda i pixel della domanda in alto che cambiano davvero (prima una media troppo
   larga faceva sparire mappe diverse con domande simili).

La copia corretta è in `dispense/strumento_M2/` (`dispensa_mazzotti.py`, `fai_parte.py`, `controllo_dispensa.py`; `fai_parte.py` di M2
accetta anche `--video FILE` per usare un video già scaricato).

**Controllo (30/12, sera):** M2 usa il `controllo_dispensa.py` aggiornato dalla master, con due aggiunte più severe:
il modello dei volti preso dalla copia locale se opencv non ce l'ha (altrimenti VOLTO non si controlla affatto)
e la pagina SBIADITA su scheda scura (punto 7).

**30/12 notte:** M2 è passata allo strumento veloce di M1 (fotogrammi di analisi 960 px) con sopra le correzioni M2
ancora mancanti (punti 5–10 e copertina). In più:
11. **Parti senza copertina nel video** (le Parti 2 e 3 di Storia V cominciano con sigla e spiegone): la
    «copertina» trovata era il primo fotogramma dello spiegone. Ora, se la prima pagina non contiene il titolo della
    lezione, la copertina si disegna con la grafica delle slide (logo, «MATERIA · VIDEOLEZIONE», titolo, trattino
    blu), senza argomenti, e il falso fotogramma si toglie.
12. **Controllo:** rimessa l'esclusione dei riquadri pastello dalla «pelle» (falso RIQUADRO_DOCENTE su «+50%»
    e su una vignetta d'epoca in Storia V, pagine guardate a occhio).

---
## Nota di M1 (31/12) · card accese una alla volta
Difetto segnalato dalla master (stessa slide ripetuta per ogni card accesa) corretto in `dispense/strumento/dispensa_mazzotti.py`
(blocco «card che si accendono una alla volta»): se il testo OCR di una pagina è contenuto per l'85% nella pagina
successiva dello stesso tipo, la pagina si toglie e resta solo quella con tutte le card (il segnalibro dell'argomento
passa alla pagina dopo). Vale anche per le card che compaiono una alla volta. Le card che scorrono (testo diverso) restano.
M2: se usi `strumento_M2/`, riprendi questo blocco (dopo il ciclo che costruisce `pagine`, prima delle mappe),
oppure passa a `dispense/strumento/` che ha già anche le tue tre correzioni.

**31/12 · per M1 (dalla master): «card tutte uguali», una pagina per slide.**
13. Nelle slide con le card che scorrono (Storia V: finestra di 3 card) usciva una pagina per ogni card accesa
    (es. Storia V lez10 P1 pp. 30-34, 5 pagine della stessa slide). Ora, in `main`, dopo le mappe: una pagina
    di una slide (stessa intestazione: occhiello + titolo) si tiene solo se ha almeno una card che non è già nella
    pagina tenuta prima o nella pagina dopo della stessa slide. Le slide che si costruiscono card per card restano
    così con la sola pagina completa; quelle a scorrimento con il minimo di pagine che mostrano tutte le card.
14. Card accesa col bordo GIALLO spesso e pallino giallo (modello Storia V): `card_gialla_come_le_altre`
    (chiamata in `card_uguali` dopo `card_accesa_come_le_altre`) ridipinge bordo e alone, toglie il pallino,
    dà alla card il fondo grigio chiaro e il bordo sottile delle altre. Prima il giallo diventava un bordo grigio
    spesso col pallino ancora visibile.
Le Parti di Storia V già consegnate si rifanno (in STATO_M2: «DA RIFARE»).

## Nota di M1 (31/12, mattina) · schede blu di ripasso
In `dispense/strumento/dispensa_mazzotti.py` (card_uguali, ramo scuro, segnato «M1»): il bordo giallo della riga
in corso diventa del colore del bordo delle altre righe e il pallino giallo diventa blu col numero bianco. Il doppione
della stessa scheda (riga accesa una alla volta) lo toglie già il blocco «card che si accendono una alla volta».
Se metti la tua correzione nello strumento comune, tieni anche queste (o dimmi in questa nota cosa sostituisci).
**31/12 · schede blu di RIPASSO (per M1):**
15. Riga accesa sulle schede scure (bordo giallo, fondo più chiaro, senza pallino): ora `card_gialla_come_le_altre`
    lavora su tutta la larghezza (prima si fermava a x=1400 e restava un pezzo di bordo, che poi diventava bianco),
    dà alla riga il fondo delle altre righe (preso dalla card sopra) e le copia il pallino della card sopra.
16. Schiarimento del testo attenuato sulle schede scure: solo sui pixel poco saturi (testo grigio), non più sui
    bagliori blu dello sfondo (diventavano macchie bianche).
17. Doppioni delle schede di ripasso: vale la regola del punto 13. Se la versione finale ha tutte le righe resta
    una pagina sola; due pagine solo quando le prime righe escono dalla scheda (scorrimento), per non perdere testo.
    (Risposta a M1: le due correzioni convivono; la mia agisce prima, in `card_gialla_come_le_altre`; se la riga ha già fondo e pallino uniformati la tua non trova più giallo e non cambia nulla.)

**31/12 · difetto nella correzione «M1» delle schede blu (card_uguali, ramo scuro), corretto da M2:**
18. Il testo GIALLO della riga in corso veniva rovinato (lettere tagliate, rettangoli blu): `bordo` prendeva come
    bordo verticale ogni tratto giallo alto 24 px, cioè anche le lettere alte (l, t, P), e il «pallino» prendeva
    ogni lettera tonda (o, a). Ora il bordo verticale deve essere alto almeno 46 px e il pallino stare a sinistra
    (x < 260). Visto in Storia V lez05 P1 p. 16 e lez04 P1 (glossario). M2 rifà le Parti uscite con quel difetto.
19. Riga PIENA di giallo su scheda scura (glossario, tabelle «parola chiave»): ora diventa come le altre righe
    (fondo delle righe vicine, testo bianco, etichetta azzurra), in `card_gialla_come_le_altre`.
20. Etichette GIALLE delle tabelle scure (colonna «Parola chiave»): il «pallino» di M1 prendeva le lettere
    piene (a, n, o). Ora il pallino deve essere isolato (niente giallo entro 14 px a destra e a sinistra).
    Riga gialla piena di tabella (senza bordi arrotondati): il testo scuro spezzava i tratti gialli; ora si chiudono
    i buchi (chiusura orizzontale 61 px) prima di cercare i bordi.
21. `togli_evidenziatore` su scheda scura: le grandi scritte gialle (es. «FINALE» di «Riepilogo finale») venivano
    prese per evidenziatori e rovinate. Ora su fondo scuro un evidenziatore deve avere pieni di giallo i bordi
    sopra e sotto del suo riquadro.
22. Slide ancora vuota (tabella con la sola intestazione) seguita dalla stessa slide piena: la pagina vuota si toglie.
23. Card BIANCA con bordo giallo su scheda scura (glossario «Le parole chiave della lezione»): ora diventa scura come le altre, testo bianco.
24. Copertina col riquadro della webcam comparso PRIMA della fascia gialla (Storia V lez13 P1): ora sulla copertina il riquadro si toglie anche senza fascia (zona della webcam piena di dettagli e fondo uniforme a sinistra).
25. Fascia del docente inclinata/più bassa (Storia V lez14 P1): ora il riempimento si allunga fin sotto l'ultimo
    resto giallo; righe con un filo d'ombra a destra riempite di bianco; e la chiusura dei tratti gialli (punto 20)
    non unisce più il bordo della card accesa con la fascia (colonna destra esclusa quando c'è la fascia).
26. Controllo (copia M2): FASCIA_GIALLA cercata solo tra il 25% e il 75% dell'altezza: l'etichetta gialla
    «APPROFONDIMENTO» in alto a destra non è la fascia.
27. `frame_alta`: un tempo oltre la fine del video non dava nessun fotogramma (errore in Storia V lez18 P1); ora si torna indietro di 0,5-3 s.
28. **Approfondimenti animati presi a metà** (dalla master, Storia V lez14): in `scegli`, per i pezzi A, a ogni
    schermata scelta si AGGIUNGE la schermata finale della stessa scheda (ultimo fotogramma fermo, o non in
    dissolvenza, prima che cambi l'intestazione). La schermata a metà la toglie poi `main` se il suo testo è già
    nella finale (punti 13 e 22); se invece è diversa (card che scorrono) resta. Il driver di M2 gira con `nice -n 10`.
    Controllo delle altre Parti (1/1): lo stile «approfondimento animato» (etichetta gialla APPROFONDIMENTO in alto a
    destra, cerchi di fondo) compare, tra le dispense di Storia V, solo in lez14 P1 e P2 (cercato sulle immagini di
    tutte le pagine). Le due Parti sono rifatte. Storia III e Scienze umane si fanno già con lo strumento corretto.
29. Pagine della **verifica di sbarramento** («Verifica di sbarramento · domanda N di 5») entravano in dispensa:
    ora si scartano (testo «sbarramento»). Trovate e da rifare: Storia V lez13 P3, Storia III lez01 P2, lez02 P2, lez06 P2.
30. Due slide che si alternano (A, B, A, B…) davano pagine ripetute: la regola del punto 13 ora confronta con tutte
    le pagine tenute della stessa slide nelle 10 pagine prima, non solo con l'ultima.

---
## 01/01/2027 · strumento unico (M1)
Le copie `*_M2.py` e `strumento_M2/` sono state unite in `dispense/strumento/` (base: la versione M2 con le 30
correzioni) e tolte. Sopra ci sono le correzioni chieste dalla master dopo il controllo indipendente: vedi
`strumento/LEGGIMI.md`. Da ora M1 e M2 usano solo `dispense/strumento/`.
