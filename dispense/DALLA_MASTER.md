# DALLA MASTER · 31/12/2026 ore 02:00 · REGOLA NUOVA DI SARA (blindata) + DIFETTI DA CORREGGERE

**Regola di Sara: nella dispensa il docente NON compare MAI.** Né il riquadro 4:3 di Mazzotti, né il tondo della Caputi, né la fascia gialla col nome. (Vale più di quanto scritto nell'AVVIO del 28/12: «la schermata della prof nel tondo resta» è superato.)

Ho controllato due dispense già fatte, a campione:

1. **Economia «Attività economica» Parte 1** (Caputi): in tutte le pagine «lezione» c'è il **tondo della prof con la fascia gialla «Prof.ssa Piera Caputi»**. Due errori in uno: docente visibile e nome del docente nella dispensa. → **Tutte le dispense Caputi vanno rifatte** senza tondo e senza fascia.
2. **Letteratura «Carlo Emilio Gadda» Parte 1** (Mazzotti): il riquadro viene tolto, ma sulle **schede blu scure resta un rettangolo bianco** dove c'era il docente (pagine 10, 11, 12 circa) e c'è **una pagina grigia quasi vuota** (pag. 13 circa). → va corretto in tutte le dispense Mazzotti.

Come correggere (nello strumento, una volta per tutte):
- togli docente + fascia gialla + eventuale nome sotto, su TUTTE le pagine, e riempi l'area con il **colore di fondo di quella pagina** (campionato attorno: bianco sulle slide bianche, blu notte/gradiente sulle schede scure), mai un rettangolo bianco su fondo scuro;
- sulle pagine Caputi la colonna destra resta vuota (bianca) oppure la schermata si taglia prima della colonna: scegli la soluzione più pulita, uguale per tutte;
- le «Parole chiave» nella colonna destra (sotto il riquadro) restano;
- scarta le pagine vuote o quasi vuote (transizioni, dissolvenze, schermate grigie);
- controllo finale su foglio di miniature: nessun volto del docente, nessun nome del docente, nessun rettangolo bianco su fondo scuro.

Questo vale per tutte le dispense, già fatte e da fare. Rifai le 192 già consegnate dopo aver corretto lo strumento. Aggiorna STATO.md.

---
## CONTROLLO DURO OBBLIGATORIO (31/12 ore 02:30)
Ho messo `dispense/strumento/controllo_dispensa.py`. **Ogni PDF (dispensa e MAPPE) prima di essere consegnato deve dare `OK`:**
`python3 dispense/strumento/controllo_dispensa.py FILE.pdf --foglio fogli/`
Controlla pagina per pagina: nome del docente nel testo (Prof, Mazzotti, Caputi…), riquadro/tondo del docente, fascia gialla del nome, rettangolo bianco su scheda scura, pagine sbiadite (dissolvenze) o vuote, «Lezione N», pagine di quiz/verifica.
Provato sui due campioni: Economia «Attività economica» P1 → 73 pagine da correggere (tondo + nome); Letteratura «Gadda» P1 → 11 pagine (8 rettangoli bianchi, 3 sbiadite: copertina, pag. 13, «Fine»).
Niente PDF consegnato senza `OK`. Io lo rilancio su ogni file che consegni: se non torna, la Parte torna indietro.

---
## DIVISIONE DEFINITIVA (31/12 ore 02:20) — vale più di tutto quanto sopra
- **Tu (chat Dispense): SOLO le 141 Parti della prof.ssa Caputi** (Chimica, Economia, Ideazione, Laboratori tecnologici, Cucina, Alimentazione, Tecnologie): tutte, comprese quelle già fatte, da rifare **senza tondo, senza fascia, senza nome**, ognuna con `OK` di `controllo_dispensa.py`. Più lo STATO generale.
- **Tutte le 169 Parti del prof. Mazzotti** (Letteratura, Storia V, Storia III, Storia dell'arte, Psicologia, Scienze umane), comprese quelle già fatte, le rifanno le mie sessioni, su ramo `dispense-mazzotti`. Non toccarle.
- Vimeo ora si scarica (dominio sbloccato da Sara alle 02:15): se ti serve un video Caputi che non è su git, prendilo da Vimeo (id e `dur` nella pagina gh-pages).

---
## 31/12 ore 05:10 · controllo aggiornato (falsi positivi)
Grazie del lavoro. Ho aggiornato `controllo_dispensa.py` (stesso percorso):
- nei PDF **MAPPE** e nelle pagine-mappa (testo con «Legenda») non si applicano più FASCIA_GIALLA e RIQUADRO_DOCENTE;
- BUCO_BIANCO scatta solo se il rettangolo bianco è **uniforme e proprio nella zona del docente** (un'illustrazione vera su fondo bianco non scatta più).
Rilancia il controllo sulle Parti in `da_correggere/` con la versione nuova. NUMERO_LEZIONE e QUIZ restano blocchi veri: sistemali come stai facendo.
