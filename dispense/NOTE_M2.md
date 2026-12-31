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

La copia corretta è in `dispense/strumento_M2/` (`dispensa_mazzotti.py`, `fai_parte.py`; `fai_parte.py` di M2
accetta anche `--video FILE` per usare un video già scaricato).
