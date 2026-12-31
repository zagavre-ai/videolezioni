# Strumento dispense · prof. Mazzotti (ramo dispense-mazzotti)

Una Parte, dall'inizio alla fine (scarica da Vimeo, timeline, impagina, controllo duro, pulizia):

    python3 dispense/strumento/fai_parte.py <tag> --pagine <checkout gh-pages>/videolezioni \
        --dest <questo ramo> --lavoro /tmp/lavoro --materia "Storia V"

- `timeline_da_video.py`: timeline [chiave, inizio, etichetta] dal video (1 fps) + `var CFG` della pagina
  (tappe = argomenti, stops = quiz). Tipi: SIGLA, COPERTINA, D0/D00, SP, T, D, A, M, R, Q, GL, RF, MAPFIN, VE, SIGLAFIN, CI, COMP.
- `dispensa_mazzotti.py`: come `dispensa.py` del ramo dispense-29-12, più: il docente non compare MAI
  (riquadro 4:3 + fascia gialla + ombra cancellati e riempiti col fondo della pagina, bianco o blu/gradiente),
  piè di pagina del video cancellato (niente «Prof. …») e schermata intera 277x156 mm, evidenziatore giallo
  tolto (card tutte uguali, parola leggibile), pagine sbiadite/vuote sostituite con un secondo vicino o scartate,
  mappa = immagine intera finale, copertina sempre prima, caratteri Figtree/Bricolage, niente PDF MAPPE se non ci sono mappe.
- `controllo_dispensa.py`: il controllo duro della master con due correzioni: i riquadri pastello delle mappe
  (pesca/paglierino) non contano più come «pelle» del docente (falso RIQUADRO_DOCENTE) e il modello dei volti
  si carica dalla copia locale se opencv non ce l'ha.
- `--materia`: la materia esatta come compare nell'intestazione del video. Se manca, quella di Letteratura V,
  Storia dell'arte V, Psicologia.

Aggiornamento 30/12 sera: dentro `dispensa_mazzotti.py` ci sono anche le tre correzioni di M2 (NOTE_M2.md) e in più:
foto e dipinti non vengono più toccati dalla «normalizzazione» delle card (prima i grigi delle foto si scurivano),
l'evidenziatore si toglie solo se attorno c'è un fondo uniforme, cambio di card riconosciuto zona per zona
(es. card che cambia sotto un dipinto), pagine prese in dissolvenza col docente sostituite da un secondo vicino.
In `timeline_da_video.py`: mappa solo se la scheda ha legenda/«mappa» (le slide con dipinti hanno colori pastello),
copertina = fotogramma completo, fermo e senza evidenziatore (anche col docente, che poi viene tolto).
