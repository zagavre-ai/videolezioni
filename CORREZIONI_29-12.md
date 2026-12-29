# Correzioni 29/12 · dopo il controllo finale (esiti/D.md)

Repository per consegne e voci: **`zagavre-ai/videolezioni`** (Lezioni è pieno: si legge soltanto). Aggiungilo alla sessione con accesso in scrittura.
- Difetti con minuto e fotogrammi: `esiti/D.md` sul ramo `controlli-29-12` di videolezioni.
- Sorgenti e consegna precedente: ramo `revisione-<tag>` su **Lezioni** (o su videolezioni per Alimentazione 5 e Storia V 4).
- Consegna: ramo `revisione-<tag>` su **videolezioni**, ramo nuovo senza storia, solo la cartella `consegna/<tag>/` con le Parti cambiate (`_vN` a pezzi da 90 MB, `SHA256.txt` dei pezzi, `scheda_pubblicazione` e `timeline` della Parte, `soste_<tag>-pN.json` se cambiano i tempi, foglio fotogrammi, json del controllo rapido, rapporto breve).
- Voci Kore nuove: `testi_voci.json` sul ramo `voci-<tag>` di videolezioni, e scrivilo alla master in chat: le genera lei subito.
- **Correggi solo il punto elencato**, ricodifica solo i tratti toccati, non rifare il montaggio. Controllo rapido OK prima di consegnare.
- Scadenza: **oggi alle 18:00**. Scrivi alla master in chat appena pushi ogni lezione.

## A · Mazzotti (chat «Correzioni 28/12 bloccanti»)
- **storia-V-lez04 P2, 2:42–5:00**: il docente parla ancora dell'argomento 3 (minoranze pacifiste, socialisti) ma sullo schermo c'è la slide dei fronti con nessuna card accesa. Metti la slide/card giusta del docente per quel parlato; la slide dei fronti parte quando lui ne parla.
- **storia-V-lez07 P1, 27:40–28:10**: la mappa «Qual è la situazione economica e sociale degli Stati Uniti dopo la guerra?» è fuori posto (dopo l'argomento 3). Verifica a quale argomento appartiene e spostala lì (stessa durata, voce invariata). Se è già giusta, scrivilo con la prova.
- **storia-arte-V-lez06 P1, 54:23–56:23**: mappa «Che cos'è l'Art Nouveau?» illeggibile (10–12 px) e «Come si sviluppa l'Art Nouveau?» tagliata ai bordi. Ridisegnale nitide, intere, ≥ 34 px, ramo per ramo sulla voce che c'è.

## B · Letteratura (chat «Correzioni Letteratura V gruppo 1»)
- **letteratura-V-lez05 P1 (59:13), lez08 P2 (34:37), lez09 P2 (55:44)**: mancano i compiti nel video. Va fatto come nelle altre: intro «Compiti» con jingle, poi i compiti del docente (testo esatto di `compiti.json` / pagina) uno alla volta con il bordo giallo, letti dalla **voce Kore** con una sola voce `COMPITI`, e la riga finale «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti». Niente coda muta. Manda subito `testi_voci.json` con le tre voci COMPITI.

## C · Cucina e Alimentazione (chat «Correzioni 28/12 Cucina e Alimentazione»)
- **alb-cucina-III-IV-lez10 (tutte e due le Parti)**: nelle schede delle domande dei quiz Q1–Q5 e in tutta la verifica (P2 50:28–58:28) la risposta giusta è evidenziata in verde. Mai le risposte nel video: schede delle domande senza evidenziazione (come nelle altre lezioni Caputi). Poi riascolta **P2 43:35** (fine del pezzo D5_6 «…e anche i costi perché. Queste sono due sezioni»): se la frase è tagliata, chiudi il pezzo alla fine della frase precedente o lascia finire la frase.
- **alb-cucina-III-IV-lez02**: P2 16:18–16:40 AP6 (Anisakis): l'immagine (sardine, sottovuoto) non è il parassita → serve un acquerello del parassita: scrivi la richiesta in `immagini.json` su `voci-alb-cucina-III-IV-lez02` di videolezioni e avvisa la master. P1 36:20–36:55 AP4: l'immagine dell'acquacoltura resta anche quando il testo parla di vendita e mercati → se c'è nel materiale un'immagine dei mercati usala, altrimenti chiedi un acquerello del mercato ittico nello stesso `immagini.json`.
- **alb-cucina-III-IV-lez03 P2, 33:55–34:00**: riascolta. Se il pezzo D9b chiude a metà frase (dopo «…farine prive di glutine classificate per origine:»), allunga il pezzo fino alla fine della frase e accendi la card «Farine di cereali: come mais, riso, miglio e sorgo».
- **alb-alimentazione-III-IV-lez01 P2**: 01:35–02:10 l'ultima card dello spiegone è tagliata sotto il piè di pagina; 35:16–35:24 nel ripasso finale la 7ª riga è tagliata e l'8ª non si vede. Dividi in due schermate o riduci l'interlinea, testo ≥ 28 px. **Non spostare la verifica**: la sosta VF in pagina ora è a 2178 s (scheda «Verifica finale» a 36:16); se cambia la durata, manda le soste.
- **alb-alimentazione-III-IV-lez03 P1**: 48:55–49:17 le 4 foto del riso non si caricano (icona rotta): rimetti le immagini dal materiale della prof. 32:10–33:23 mappa 3 con scritte 27 px: dividila in due schermate, ≥ 34 px.
- **alb-alimentazione-III-IV-lez04**: 5 mappe senza voce Kore (P1 18:48, 35:01, 46:58; P2 14:22, 23:17) e lo spiegone di P2 che le riusa. Scrivi i testi delle voci MAPPA (parole della mappa della prof) in `testi_voci.json` su `voci-alb-alimentazione-III-IV-lez04` di videolezioni e avvisa: le genero subito. Poi mappe costruite ramo per ramo sulla voce.

## D · Chimica e Laboratori (chat «Correzioni Chimica e Laboratori 28/12»)
- **moda-chimica-III-IV-lez11 P1, 0:20–1:00**: in copertina c'è ancora il segnaposto «acquerello in arrivo: IMG_COPERTINA». Metti l'acquerello di copertina (se non c'è, chiedilo con `immagini.json` su `voci-moda-chimica-III-IV-lez11` di videolezioni e avvisa).
- **moda-laboratori-III-IV-lez04 P1, 44:50–45:00**: c'è la scheda «Verifica finale» ma la verifica è solo alla fine della Parte 2. Togli la scheda dalla Parte 1 (con la sua transizione) e lascia sigla finale e passaggio come nelle altre Parti 1.
- **moda-laboratori-III-IV-lez07 P1 (Q1 6:58–7:30, Q2 34:20–34:55, 45:49–46:25) e P2 (29:15, 29:25)**: nella dissolvenza a nero di ogni domanda restano visibili la riga verde e «Risposta giusta: A/B». La dissolvenza deve partire dalla domanda senza risposta.

## E · Ideazione (chat «Correzioni Ideazione 28/12»)
- **moda-ideazione-III-IV-lez19 P1, 0:28 e 0:55**: riascolta: i pezzi della prof iniziano con «aver trattato quindi l'evoluzione…» e «con quella che è la storia dei popoli islamici». Se sono frasi iniziate a metà, fai cominciare il pezzo dall'inizio della frase; se sono inizi veri, scrivilo con la trascrizione.
- **moda-ideazione-III-IV-lez12, P1 18:14.5 e P2 37:51.2**: per 0,3–0,4 s nella dissolvenza si vede la risposta giusta. Stessa correzione della dissolvenza (parte dalla domanda senza risposta).

## Decisioni della master (non si correggono)
- Economia 1: tabelle del docente a 26 px → accettate (come Economia 3, 27 px).
- Economia 3: tondo della prof → lasciato com'è, deciso con Sara.
- Pagine già corrette dalla master: Ideazione 7 (durata), Alimentazione 10 e Tecnologie 3 (pagina sul video giusto), Alimentazione 1 (sosta verifica a 2178 s).
