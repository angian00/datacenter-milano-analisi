#!/usr/bin/env python3
"""Riduce un testo estratto ai soli paragrafi rilevanti, entro un tetto di token.

Scopo: portare nel contesto del modello solo i passaggi utili (parole chiave, cifre con unità), non l'intero documento.
Input: file di testo (output di estrai_testo.py) e un elenco di parole chiave.
Output: testo ridotto su stdout (o in --out), con intestazione che riporta token prima e dopo.

Uso:
  python3 scripts/riduci_testo.py fonti/testo_completo/doc.txt --parole "MW,PUE,data center,Milano" \
      --max-token 1500 [--contesto 0] [--out ridotto.md]
Criterio: un paragrafo ottiene punti per ogni parola chiave trovata e per ogni numero seguito da un'unità
(MW, GW, MWh, GWh, kWh, %, m3, litri, euro, ecc.). Si tengono i paragrafi migliori fino al tetto, nell'ordine originale.
La stima dei token è approssimata (caratteri / 4).
"""
import argparse
import re
import sys
from pathlib import Path

UNITA = r"(?:MW|GW|kW|TW|MWh|GWh|TWh|kWh|%|m3|m³|mc|litri|l/kWh|ettari|ha|m2|m²|mq|euro|€|milioni|miliardi|tCO2|kgCO2|°C)"
RE_NUMERO_UNITA = re.compile(r"\d[\d.,]*\s?" + UNITA, re.IGNORECASE)


def paragrafi(t: str):
    blocchi = [b.strip() for b in re.split(r"\n\s*\n", t) if b.strip()]
    if len(blocchi) <= 3 and len(t.splitlines()) > 30:  # testo senza righe vuote (tipico dei PDF): raggruppa per righe
        righe = [r for r in t.splitlines() if r.strip()]
        blocchi = ["\n".join(righe[i:i + 6]) for i in range(0, len(righe), 6)]
    return blocchi


def punteggio(par: str, parole):
    p = par.lower()
    pt = sum(2 for w in parole if w in p)
    pt += min(len(RE_NUMERO_UNITA.findall(par)), 3)
    return pt


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--parole", required=True, help="parole chiave separate da virgola")
    ap.add_argument("--max-token", type=int, default=1500)
    ap.add_argument("--contesto", type=int, default=0, help="paragrafi adiacenti da includere")
    ap.add_argument("--out")
    a = ap.parse_args()
    testo = Path(a.file).read_text(encoding="utf-8", errors="replace")
    parole = [w.strip().lower() for w in a.parole.split(",") if w.strip()]
    pars = paragrafi(testo)
    punti = [punteggio(p, parole) for p in pars]
    ordine = sorted(range(len(pars)), key=lambda i: (-punti[i], i))
    scelti, budget = set(), a.max_token * 4
    for i in ordine:
        if punti[i] == 0:
            break
        gruppo = range(max(0, i - a.contesto), min(len(pars), i + a.contesto + 1))
        costo = sum(len(pars[j]) for j in gruppo if j not in scelti)
        if costo > budget:
            continue
        scelti.update(gruppo)
        budget -= costo
    ridotto = "\n\n".join(pars[i] for i in sorted(scelti))
    intest = (f"<!-- origine={a.file} token_originali~{len(testo)//4} token_ridotti~{len(ridotto)//4} "
              f"paragrafi={len(scelti)}/{len(pars)} -->\n\n")
    if not scelti:
        intest += "(nessun paragrafo con parole chiave o cifre con unità)\n"
    risultato = intest + ridotto + "\n"
    if a.out:
        Path(a.out).write_text(risultato, encoding="utf-8")
        print(f"{a.out}  {intest.strip()}")
    else:
        sys.stdout.write(risultato)


if __name__ == "__main__":
    main()
