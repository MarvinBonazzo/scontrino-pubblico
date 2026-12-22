# Scontrino dello Stato

Un anno di soldi pubblici raccontato a storie, una schermata alla volta, per ragazzi delle medie e delle superiori: quanto spende lo Stato per ognuno di noi, per cosa, da dove arrivano i soldi e perché non bastano. Finisce con uno scontrino di carta di un giorno qualunque.

Progetto gemello dello **Scontrino dello Stipendio** (repo `scontrino-stipendio`): stesso stile, stessi colori, stessa navigazione, stessi dati. Questo mostra i soldi di tutti; quello cosa paghi tu partendo dal tuo stipendio. Si linkano a vicenda.

La parola "Wrapped" non si usa: i due progetti si chiamano Scontrino dello Stato e Scontrino dello Stipendio. Il repo si chiama ancora `scontrino-pubblico` per non rompere i link.

## File
- `anteprima.png`: l'immagine che si vede quando si manda il link in chat (1200×630).
- `index.html`: pagina unica e autosufficiente (HTML + CSS + JS inline). Unica risorsa esterna: Google Fonts (Archivo, Space Mono). Si apre anche con un doppio clic.
- La vecchia pagina con la scelta dei Comuni (con `comuni-12mesi.json` e `scripts/aggiorna_comuni.py`) è stata tolta il 14 novembre 2026. È recuperabile dalla cronologia di git, commit `c51d039`.

## Struttura
- Ogni schermata è un `<section class="slide COLORE">` dentro `<main class="phone">`.
- Colori di sfondo: `.y` giallo, `.p` rosa, `.b` blu, `.o` arancio, `.l` lilla, `.k` nero (solo scontrino finale).
- Navigazione: tocco a destra = avanti, tocco nel 30% sinistro = indietro, dito che scorre a sinistra o a destra, frecce da tastiera, frecce ai lati del telefono sul computer (`#nav`). Le schermate non attive sono `visibility:hidden`, e con un pannello aperto quello che sta sotto è `inert` (`fermaSotto()`). `annuncia()` legge la schermata a chi usa un lettore di schermo. Le barre in alto si generano da sole contando le slide.
- Le storie sono uguali per tutti gli anni: i numeri non sono scritti nell'HTML ma messi da `render(anno)`. Nel testo `<span data-f="chiave">` riceve una cifra o una frase dall'oggetto `F`, `<span data-k="chiave" data-d="2">` un numero gigante animato, e le barre `<div class="cmp" id="cmp-…">` si costruiscono con `barre()`.
- Dati di ogni anno nel blocco `DATI` (tra `DATI-INIZIO` e `DATI-FINE`), generato da `scripts/dati_anni.py`: residenti, 13 voci di spesa `v` (stesso ordine di `VOCI`), 11 entrate `ent` (stesso ordine di `ENTRATE`), debito, sottovoci di sanità `san` e sussidi `sus`, ricerca di base `ric`, università `uni`, indice dei prezzi `ipca`. `SOLO_TOTALI` ha il 2025, solo spesa ed entrate totali.
- Dopo lo scontrino, con il bottone "Guarda l'andamento dal 2001": `#tendenza` (grafico 2001-2025, confronto con l'anno prima, "cosa è successo", spiegazione dell'inflazione con il calcolo) e `#fine` (una linea per voce e il bottone "Guarda tutti gli anni", che apre `#pick`). Un link con `#2012` apre quell'anno.
- "Cosa è successo" è nell'oggetto `NOTE`, una o due frasi di fatti per anno; gli anni senza nota ricevono una frase fatta con i numeri.

## Dati (non inventare numeri)
- Spesa ed entrate pubbliche 2024: Eurostat (`gov_10a_exp` per funzione COFOG, `gov_10a_main`), in milioni di euro. È l'ultimo anno con la spesa divisa per voce: il 2025 esce a inizio 2027.
- Debito pubblico a fine 2024: 2.966,9 miliardi (Banca d'Italia, dato rivisto a febbraio 2026), costante `DEBITO`.
- Residenti: 58.934.177 (ISTAT, 1° gennaio 2025).
- Formula per gli euro al giorno: `spesa in € / 58.934.177 / 365`.

Tutte le cifre delle storie si calcolano da `DATI` con questa formula, anche le frasi ("quasi 1 euro su 3", "quasi 10 volte le università", l'IVA sulla felpa con l'aliquota di quell'anno). "Il resto" delle entrate si fa per differenza, così la somma torna con il totale (nel 2024: 2,98).
- Altri anni: dal 2001 al 2023 e il 2025 dall'ultima edizione Eurostat, debito da Eurostat `gov_10dd_edpt1`, residenti Eurostat `demo_pjan` (dati ISTAT) più ISTAT per l'ultimo anno, prezzi Eurostat `prc_hicp_aind`. Per rifarli: `python3 scripts/dati_anni.py` (il 2024 resta fisso nello script, `FISSI_2024`).
- Le storie usano gli euro di ogni anno; grafico, riquadri e linee delle voci sono sempre in euro del 2024: euro dell'anno × `ipca 2024 / ipca dell'anno`. Non c'è un bottone per cambiare.

**Stessi numeri dello Scontrino dello Stipendio**: le 13 voci del 2024 (nomi in `VOCI`, milioni in `FISSI_2024`), le entrate totali, IVA, accise e residenti devono restare uguali a quelli di `scontrino-stipendio/index.html`. Se cambi un dato, cambialo in tutti e due.

## Fine della storia
Sotto lo scontrino: "Ricomincia", poi "Guarda l'andamento dal 2001", il link "Scontrino dello Stipendio" e il bottone "Fonti, calcoli e numeri interi". Toccare lo scontrino non va avanti. Le due schermate dell'andamento (classe `extra`) non fanno parte della storia: si aprono solo con il bottone, con le loro barre in alto (`mostra(EXTRA, 0)`). In fondo all'andamento (`#fine`): "Guarda tutti gli anni" e "Torna allo scontrino"; anche tornando indietro dalla prima schermata dell'andamento si torna allo scontrino. Il bottone apre il pannello `#info` dell'anno scelto: spesa ed entrate in euro interi, deficit, debito, residenti, le formule, euro di allora ed euro del 2024, perché il 2025 ha solo i totali, e i link alle fonti. Se cambi un dato, il pannello si aggiorna da solo tranne i testi delle fonti.

## Parole spiegate (glossario)
Ogni parola tecnica si scrive `<u data-w="chiave">parola</u>` e toccandola si apre un cartoncino in basso. Le spiegazioni sono nell'oggetto `GLOSS`, una o due frasi senza altre parole difficili. Se aggiungi una parola tecnica nuova, aggiungi anche la sua voce.

## Regole di testo
- Si dà sempre del tu, con rispetto.
- Diretto, senza addolcire: "Pensioni" e "anziani", non "nonni"; "Sussidi e assistenza", non "aiuti a chi ha bisogno".
- Linguaggio per un ragazzo di 12-14 anni: frasi brevi, niente sigle senza spiegazione.
- Solo informazioni utili a capire come vengono usati i soldi, niente curiosità fini a sé stesse.
- Tono neutro: fatti e confronti, nessun giudizio politico.
- Ricordare sempre che è una media divisa per tutti i residenti, non quanto paga una persona.

## Come lavorare con Marvin
- Scrivere in italiano, risposte dirette e brevi.
- Spiegare i concetti tecnici con un'analogia e un esempio pratico.
- Le richieste sono spesso brevi: fare esattamente quella modifica, senza riscrivere il resto.
- Se chiede solo una spiegazione, non modificare i file.

## Idee per i prossimi passi
- Versione per il proprio Comune, con i dati SIOPE (vedi la vecchia pagina nella cronologia di git).
- Pulsante per esportare lo scontrino finale come immagine da condividere.
