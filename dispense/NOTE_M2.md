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

Inoltre `fai_parte.py` di M2 accetta `--video FILE` per usare un video già scaricato.
