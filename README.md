# Scontrino dello Stato

Un anno di soldi pubblici in un minuto: quanto spende lo Stato per ognuno di noi, per cosa, da dove arrivano i soldi e perché non bastano. Raccontato a storie, una schermata alla volta, e chiuso da uno scontrino di carta di un giorno qualunque.

### 👉 [Apri lo Scontrino dello Stato](https://marvinbonazzo.github.io/scontrino-pubblico/)

Progetto gemello: **[Scontrino dello Stipendio](https://marvinbonazzo.github.io/scontrino-stipendio/)**, che parte dal tuo stipendio e mostra quanto ci metti tu e in cosa finisce ([codice](https://github.com/MarvinBonazzo/scontrino-stipendio)). I due usano gli stessi numeri e si linkano a vicenda.

---

## Cosa racconta

1. **Quanto spende per te.** 51,56 € al giorno, 18.820 € l'anno per ogni persona che vive in Italia, neonati compresi.
2. **Le voci più grandi.** Pensioni, sanità, sussidi, scuola, interessi sul debito, con confronti concreti.
3. **Da dove arrivano i soldi.** Contributi, IRPEF, IVA, accise: anche chi non lavora ancora paga qualcosa a ogni acquisto.
4. **Perché i conti non tornano.** 3,40 € al giorno presi in prestito e un debito di 50.343 € a testa.
5. **Lo scontrino.** Un giorno qualunque del 2024, voce per voce, per un residente.
6. **Com'è andata dal 2001.** Sotto lo scontrino, il bottone **Guarda l'andamento dal 2001** apre un grafico di spesa ed entrate al giorno dal 2001 al 2025, i numeri confrontati con l'anno prima, cosa è successo quell'anno e una piccola linea per ogni voce di spesa.

Grafico e confronti sono tutti in euro del 2024: ogni anno è trasformato con l'indice dei prezzi, così l'inflazione non falsa il confronto. Il calcolo è scritto sotto il grafico. Le storie invece usano gli euro di quell'anno, quelli scritti nei conti.

In fondo, **Guarda tutti gli anni** fa scegliere un anno dal 2001 al 2024: la storia intera si rifà con i numeri di quell'anno, scontrino compreso. Si può anche aprire un anno direttamente, per esempio [`#2012`](https://marvinbonazzo.github.io/scontrino-pubblico/#2012). Il 2025 è nel grafico solo con i totali, perché la spesa divisa per voce esce a inizio 2027.

In fondo, il bottone **Fonti, calcoli e numeri interi** mostra tutti i numeri in euro interi (non a testa e non al giorno), le formule usate e i link alle fonti.

Ogni parola tecnica (deficit, BTP, accise…) è sottolineata: toccandola si apre una spiegazione di una o due frasi.

## Perché ti puoi fidare

- **Solo dati ufficiali.** Spesa ed entrate 2024 di Eurostat (tabelle `gov_10a_exp` e `gov_10a_main`), debito pubblico di Banca d'Italia, residenti ISTAT al 1° gennaio 2025. Il 2024 è l'ultimo anno con la spesa divisa per voce: il 2025 esce a inizio 2027.
- **Gli altri anni con lo stesso metodo.** Dal 2001 al 2023 e i totali del 2025 vengono dall'ultima edizione Eurostat (spesa, entrate, debito con la tabella `gov_10dd_edpt1`, prezzi con `prc_hicp_aind`) e dai residenti ISTAT. Lo script [`scripts/dati_anni.py`](scripts/dati_anni.py) li riscarica tutti dalle fonti e aggiorna la pagina.
- **Un calcolo solo.** Ogni cifra "al giorno, a testa" è il totale diviso per i residenti (58.934.177 per il 2024) e per 365 giorni.
- **Non è quanto paghi tu.** È la spesa totale divisa per tutti. Quanto ci metti tu dipende dal tuo reddito: per quello c'è lo Scontrino dello Stipendio.
- **Codice aperto.** Tutto è in un solo file, [`index.html`](index.html). Niente account, niente tracciamento: l'unica cosa scaricata da fuori sono i caratteri, da Google Fonts.

## Vedere la pagina sul tuo computer

Basta aprire `index.html` con un doppio clic.
