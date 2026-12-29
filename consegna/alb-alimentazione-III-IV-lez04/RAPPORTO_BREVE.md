# Alimentazione 4 «Il mondo vegetale» · correzione 29/12 (v3)
Sorgente: i video `_v2` della consegna 28/12 (sha256 uguale a quello del ramo revisione su Lezioni). Ricodificate solo le 5 scene delle mappe; il resto è copiato senza ricodifica (da un fotogramma chiave al successivo).

## Bloccante: 5 mappe senza voce Kore — CORRETTO
Voci MAPPA_1…5 dal ramo `voci-alb-alimentazione-III-IV-lez04` di videolezioni (r 1,00, bordi 0,0). Abbinamento: M1 ortaggi=MAPPA_2, M2 cottura/gamme=MAPPA_1, M3 frutta=MAPPA_3, M5 legumi/funghi/tartufi=MAPPA_4, M6 erbe/spezie=MAPPA_5.
Ogni scena è la stessa mappa di prima (stessa struttura, parole, colori BES, legenda in alto a destra, stessa grafica): ogni ramo ora entra quando la voce comincia a leggerlo (riquadro con la sua freccia, riquadro giallo acceso finché la voce legge quel ramo), mappa intera ferma 4,2 s alla fine, poi dissolvenza. La voce parte a 0,6 s dall'inizio della scena, con dissolvenze di 30 ms ai bordi; volume portato a −16 LUFS.
| Scena | Prima | Ora | Voce |
|---|---|---|---|
| P1 M1 ortaggi (1127,9 s) | 26,3 s | 37,23 s | 30,77 s |
| P1 M2 cottura/gamme | 38,2 s | 61,13 s | 54,66 s |
| P1 M3 frutta | 36,6 s | 60,43 s | 53,98 s |
| P2 M5 legumi/funghi/tartufi | 37,4 s | 56,20 s | 49,73 s |
| P2 M6 erbe/spezie | 26,3 s | 29,33 s | 22,86 s |
Fondo delle scene: il sottofondo musicale originale (molto basso) è stato prolungato con dissolvenze incrociate.
**Durata nuova:** P1 3015,70 s (50,26 min; prima 2958,17), 90471 fotogrammi; P2 1857,50 s (30,96 min; prima 1836,33), 55725 fotogrammi. Pesi 385 MB e 340 MB.
**Soste da aggiornare in pagina** (`soste_alb-alimentazione-III-IV-lez04-p1.json` e `-p2.json`; ogni scheda quiz/verifica guardata con un fotogramma a t−0,1 s): P1 Q1 1200,03 · Q2 2204,77 · Q3 2949,57; P2 Q4 456,23 · Q5 947,73 · Q6 1476,77 · VF 1659,27. La durata nella pagina va aggiornata (P1 +57,53 s, P2 +21,17 s). `timeline_ParteN_v3.json` e `scheda_pubblicazione_ParteN_v3.json` rigenerati sul video nuovo. I `.vtt` NON sono stati toccati: dopo ogni scena allungata i tempi del parlato della prof si spostano (+10,93 s da 1154 s; +33,8 s da 2139 s; +57,5 s da 2855 s in P1; +18,1 s da 899,8 s in P2): vanno spostati di conseguenza (non fatto).
## Spiegone di P2 (0:15–0:46)
Usa le stesse immagini finali delle mappe M1, M2, M3 (mappa intera): le mappe sono identiche a prima (cambia solo il tempo di costruzione), quindi non è stato toccato; audio dello spiegone invariato.
## Audio
Tutto l'audio fuori dalle 5 scene è quello del v2. Per tenere il picco sotto −1 dBTP dopo la nuova codifica AAC ho passato un limitatore a −3,6 dBFS su P1 (e −2,5 su P2): taglia solo pochi picchi (P1 −1,3 dBTP, P2 −1,7). Volume −16,1 / −16,0 LUFS.
## Non verificato
- Il momento esatto in cui la voce comincia ogni ramo è stimato (nessun riconoscimento vocale a disposizione): conteggio delle lettere e delle pause + aggancio alle pause della voce; scarto atteso ±0,5–1 s. L'ho controllato con i fotogrammi solo a campione (M1, M2), non ascoltato.
- Scritte delle mappe: stessa grandezza del v2 (la misura in pixel non è stata rifatta): non ridisegnate, come richiesto («stessa struttura, parole, colori»).
- Sincronia labbra e docente: non toccata (video e audio copiati; scarto da codifica AAC ≤ 0,02 s).
- Il controllo di un agente separato non c'è stato.

## Controllo rapido (copia dello strumento con OCR a tempo limitato: con il carico della macchina l'OCR completo non finiva)
P1 ESITO OK (50,26 min, −16,1 LUFS, picco −1,3 dBTP, 0 pause mute, 0 nomi nel piè, 0 fasce, 0 schermate ferme). P2 ESITO OK (30,96 min, −16,0 LUFS, picco −1,7 dBTP, stesse misure a zero). «Titolo in copertina» P2 0/2 parole: la Parte 2 non ha copertina (stesso valore del v2 di P2 su altro conteggio: non toccata). Fogli guardati (24 fotogrammi per Parte).
