# Ideazione 19 · Il costume extraeuropeo · Parte 1 · Correzioni 29/12

**Esito: i due inizi della prof sono frasi intere. Il video non cambia, non serve un `_vN`.** Cambia solo il `.vtt`, che aveva perso la prima parola dei due pezzi.

## Cosa ho controllato
Ho confrontato il video consegnato con la trascrizione della registrazione originale della prof (`trasc.json` sul ramo `voci-moda-ideazione-III-IV-lez19`) e con le pause mute del video (silencedetect −38 dB, 0,18 s).

| Pezzo | Trascrizione dell'originale | Nel video |
|---|---|---|
| 0:28 | «**Dopo** aver trattato quindi l'evoluzione dell'abbigliamento inerente all'Europa…» (inizia a 1,06 s, dopo una pausa) | silenzio 27,14–28,72 s, poi la voce a 28,72 s. Il `.vtt` ora dice «Dopo aver trattato quindi l'evoluzione» da 28,76 s |
| 0:55 | «**Iniziamo** con quella che è la storia dei popoli islamici.» (inizia a 22,05 s, dopo una pausa) | silenzio 54,02–55,61 s, poi la voce a 55,61 s. Il `.vtt` ora dice «Iniziamo con quella che è la storia…» da 55,65 s |

Prova che la prima parola è dentro l'audio: il primo pezzo nel video dura da 28,76 a 49,04 s, cioè 20,28 s. Nell'originale la stessa porzione (da «Dopo» a «…giapponese») dura 20,32 s. Se «Dopo» (circa 0,4 s) mancasse, il pezzo sarebbe più corto di 0,4 s.

## Cosa non ho verificato
- Non ho potuto trascrivere di nuovo l'audio del video con un riconoscimento vocale: il modello non è scaricabile da questa rete. La prova è la trascrizione dell'originale più le pause e le durate misurate.
- Non ho riascoltato a orecchio.
- Non ho riletto tutti gli altri cue del `.vtt`.

## File
- `Ideazione_Lez19_Parte1.vtt` (corretto)
