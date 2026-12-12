#!/usr/bin/env python3
"""Rifà i numeri di tutti gli anni dello Scontrino dello Stato e li scrive in index.html.

Scarica dalle fonti ufficiali, senza stime:
  - Eurostat gov_10a_exp: spesa pubblica per funzione (COFOG), milioni di euro
  - Eurostat gov_10a_main: entrate pubbliche, e spesa ed entrate totali del 2025
  - Eurostat gov_10dd_edpt1: debito pubblico a fine anno
  - Eurostat prc_hicp_aind: indice dei prezzi al consumo armonizzato (per "Euro del 2024")
  - Eurostat demo_pjan: residenti al 1° gennaio, come li manda ISTAT
  - ISTAT 22_289 (DCIS_POPRES1): residenti al 1° gennaio degli ultimi anni, anche quelli che Eurostat non ha ancora

Il 2024 NON viene riscaricato: resta uguale allo Scontrino dello Stipendio (vedi FISSI_2024).

Uso:
    python3 scripts/dati_anni.py            # scarica e aggiorna il blocco DATI in index.html
    python3 scripts/dati_anni.py --stampa   # scarica e stampa il blocco, senza toccare index.html
"""
import argparse
import csv
import io
import json
import re
import sys
import urllib.request
from pathlib import Path

EUROSTAT = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
ISTAT = "https://esploradati.istat.it/SDMXWS/rest/data/IT1,22_289,1.0/A.IT.JAN.9.TOTAL.99?startPeriod=2002"
ANNI = range(2001, 2025)          # anni con la storia completa (spesa divisa per voce)
ANNO_SOLO_TOTALI = 2025           # anno con solo spesa ed entrate totali

# 2024: gli stessi numeri dello Scontrino dello Stipendio (Eurostat di inizio 2026,
# debito Banca d'Italia rivisto a febbraio 2026, residenti ISTAT al 1° gennaio 2025).
FISSI_2024 = {
    "pop": 58934177,
    "v": [359572, 146075, 108563, 89180, 87789, 82625, 60557, 51824, 39094, 28301, 19828, 18774, 16973],
    "ent": [278140, 273638, 145187, 99042, 65371, 58665, 51753, 34434, 16729, 13066, 0],
    "debito": 2966900,
}


def scarica(url, timeout=300, accept="application/json"):
    req = urllib.request.Request(url, headers={"User-Agent": "scontrino-dello-stato", "Accept": accept})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def eurostat(tabella, filtri, chiave):
    """Restituisce {codice: {anno: valore}} per la dimensione `chiave`."""
    q = "&".join(f"{k}={v}" for k, vs in filtri.items() for v in (vs if isinstance(vs, list) else [vs]))
    j = json.loads(scarica(f"{EUROSTAT}{tabella}?format=JSON&lang=EN&geo=IT&{q}"))
    dims, size = j["id"], j["size"]
    cats = {d: {v: k for k, v in j["dimension"][d]["category"]["index"].items()} for d in dims}
    out = {}
    for idx, val in j["value"].items():
        i, c = int(idx), []
        for s in reversed(size):
            c.append(i % s)
            i //= s
        k = {d: cats[d][x] for d, x in zip(dims, reversed(c))}
        out.setdefault(k[chiave], {})[int(k["time"])] = val
    return out


def residenti():
    """Residenti al 1° gennaio: Eurostat (dati ISTAT), più gli ultimi anni direttamente da ISTAT."""
    pop = eurostat("demo_pjan", {"age": "TOTAL", "sex": "T"}, "age")["TOTAL"]
    testo = scarica(ISTAT, timeout=600, accept="application/vnd.sdmx.data+csv;version=1.0.0").decode("utf-8-sig")
    righe = csv.DictReader(io.StringIO(testo))
    pop.update({int(r["TIME_PERIOD"]): int(float(r["OBS_VALUE"])) for r in righe})
    return pop


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stampa", action="store_true")
    args = ap.parse_args()

    cofog = ["GF01", "GF02", "GF03", "GF04", "GF05", "GF06", "GF07", "GF08", "GF09", "GF10",
             "GF0104", "GF0107", "GF0405", "GF0701", "GF0702", "GF0703", "GF0704",
             "GF0904", "GF1001", "GF1002", "GF1003", "GF1004", "GF1005", "GF1007"]
    print("Scarico la spesa per funzione…", file=sys.stderr)
    e = eurostat("gov_10a_exp", {"unit": "MIO_EUR", "sector": "S13", "na_item": "TE", "cofog99": cofog}, "cofog99")
    voci_entrate = ["TR", "TE", "D61REC", "D51A_C1REC", "D211REC", "D21REC", "D29REC", "D51B_C2REC",
                    "P11_P12_P131", "D7REC", "D9REC", "D91REC", "D4REC", "D5REC"]
    print("Scarico le entrate…", file=sys.stderr)
    m = eurostat("gov_10a_main", {"unit": "MIO_EUR", "sector": "S13", "na_item": voci_entrate}, "na_item")
    print("Scarico debito e prezzi…", file=sys.stderr)
    deb = eurostat("gov_10dd_edpt1", {"unit": "MIO_EUR", "sector": "S13", "na_item": "GD"}, "na_item")["GD"]
    hicp = eurostat("prc_hicp_aind", {"unit": "INX_A_AVG", "coicop": "CP00"}, "coicop")["CP00"]
    print("Scarico i residenti da ISTAT (può metterci qualche minuto)…", file=sys.stderr)
    pop = residenti()

    r = lambda x: int(round(x))
    dati = {}
    for y in ANNI:
        g = lambda c: e[c][y]
        n = lambda c: m[c][y]
        pens = g("GF1002") + g("GF1003")
        v = [pens, g("GF07"), g("GF10") - pens, g("GF09"), g("GF0107"), g("GF01") - g("GF0107"),
             g("GF04") - g("GF0405"), g("GF0405"), g("GF03"), g("GF02"), g("GF05"), g("GF08"), g("GF06")]
        ent = [n("D61REC"), n("D51A_C1REC"), n("D211REC"), n("D21REC") - n("D211REC"), n("D29REC"),
               n("D51B_C2REC"), n("P11_P12_P131"), n("D7REC") + n("D9REC") - n("D91REC"), n("D4REC"),
               n("D5REC") - n("D51A_C1REC") - n("D51B_C2REC") + n("D91REC")]
        ent.append(n("TR") - sum(ent))                       # piccole entrate non elencate, così la somma è il totale
        d = {"pop": pop[y + 1], "v": [r(x) for x in v], "ent": [r(x) for x in ent], "debito": r(deb[y]),
             "san": [r(g(c)) for c in ("GF0703", "GF0702", "GF0701", "GF0704")],
             "sus": [r(g(c)) for c in ("GF1001", "GF1004", "GF1005", "GF1007")],
             "ric": r(g("GF0104")), "uni": r(g("GF0904")), "ipca": hicp[y]}
        if y == 2024:
            d.update(FISSI_2024)
        dati[y] = d
    y = ANNO_SOLO_TOTALI
    solo = {"pop": pop.get(y + 1), "spesa": r(m["TE"][y]), "entrate": r(m["TR"][y]), "debito": r(deb[y]), "ipca": hicp[y]}
    if not solo["pop"]:
        sys.exit(f"ISTAT non ha ancora i residenti al 1° gennaio {y + 1}: senza non si può dividere a testa.")

    righe = [f"  {y}:{json.dumps(d, separators=(',', ':'))}," for y, d in dati.items()]
    blocco = ("/* DATI-INIZIO: generato da scripts/dati_anni.py, non modificare a mano */\n"
              "const DATI = {\n" + "\n".join(righe) + "\n};\n"
              f"const SOLO_TOTALI = {{anno:{y},{json.dumps(solo, separators=(',', ':'))[1:]};\n"
              "/* DATI-FINE */")
    if args.stampa:
        print(blocco)
        return
    pagina = Path(__file__).resolve().parent.parent / "index.html"
    testo = pagina.read_text(encoding="utf-8")
    nuovo, quanti = re.subn(r"/\* DATI-INIZIO.*?/\* DATI-FINE \*/", lambda _: blocco, testo, flags=re.S)
    if quanti != 1:
        sys.exit("Non trovo il blocco DATI in index.html")
    pagina.write_text(nuovo, encoding="utf-8")
    print(f"Aggiornato {pagina}: anni {min(dati)}–{max(dati)} e totali {y}.", file=sys.stderr)


if __name__ == "__main__":
    main()
