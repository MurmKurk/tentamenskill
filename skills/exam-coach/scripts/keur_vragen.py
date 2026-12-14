#!/usr/bin/env python3
"""Keurt meerkeuzevragen voordat de student ze ziet.

Gebruik:  python scripts/keur_vragen.py vragen.json

vragen.json is een lijst:
[
  {
    "vraag": "Een patiënt kan na een beroerte ...",
    "opties": {"A": "...", "B": "...", "C": "...", "D": "..."},
    "goed": "C",
    "onderwerp": "taal en hersenen"        (optioneel)
  }
]
"opties" mag ook een lijst zijn; dan zijn de letters A, B, C, ... op volgorde.

Uitvoer: per vraag de problemen (FOUT = herschrijven, LET OP = nakijken),
daarna een oordeel over de hele reeks. Exitcode 1 als er iets FOUT is.
Alleen standaardbibliotheek, werkt overal waar Python 3 draait.
"""
import json
import re
import sys
from collections import Counter

VERBODEN = re.compile(
    r"\b(alle (bovenstaande|antwoorden)|geen van (de )?(bovenstaande|antwoorden)|"
    r"all of the above|none of the above|zowel a als b)\b",
    re.I,
)
# Vaste antwoordvormen (stellingen, combinaties): daar zegt lengte niets.
VAST = re.compile(r"\b(stelling|uitspraak|beide|alleen [ivx\d]+|i en ii|1 en 2)\b", re.I)


def woorden(t):
    return len(re.findall(r"\w+", str(t)))


def normaliseer(v, i):
    opties = v.get("opties") or v.get("options") or {}
    if isinstance(opties, list):
        opties = {chr(65 + k): o for k, o in enumerate(opties)}
    goed = str(v.get("goed") or v.get("correct") or "").strip().upper()[:1]
    return {
        "nr": v.get("nr", i + 1),
        "vraag": str(v.get("vraag") or v.get("question") or ""),
        "opties": {str(k).strip().upper()[:1]: str(o) for k, o in opties.items()},
        "goed": goed,
        "onderwerp": v.get("onderwerp", ""),
    }


def stammen(t):
    # shortcut: eerste 5 letters als stam, vangt lokaal/lokalen en resultaat/resultaten; geen echte stemmer
    return {w[:5] for w in re.findall(r"[a-zà-ÿ]{5,}", str(t).lower())}


def echo(v):
    """Woorden uit de vraagstam die alleen in het goede antwoord terugkomen: raadbaar zonder kennis."""
    o = v["opties"]
    if v["goed"] not in o:
        return set()
    andere = set().union(*(stammen(t) for k, t in o.items() if k != v["goed"]))
    return (stammen(v["vraag"]) & stammen(o[v["goed"]])) - andere


def keur(v, n_opties):
    fout, let_op = [], []
    o = v["opties"]
    if not v["vraag"].strip():
        fout.append("vraagtekst ontbreekt")
    if len(o) != n_opties:
        fout.append(f"{len(o)} opties in plaats van {n_opties}")
    if v["goed"] not in o:
        fout.append(f"goed antwoord '{v['goed']}' is geen van de opties")
    teksten = [t.strip().lower() for t in o.values()]
    if len(set(teksten)) < len(teksten):
        fout.append("twee opties zijn gelijk")
    for k, t in o.items():
        if VERBODEN.search(t):
            fout.append(f"optie {k} is 'alle/geen van bovenstaande'")
        if not t.strip():
            fout.append(f"optie {k} is leeg")

    e = echo(v)
    if len(e) >= 2:  # 1 gedeeld woord is te vaak toeval; LET OP en geen FOUT omdat het een grove maat is
        let_op.append(f"woorden uit de vraag komen alleen in het goede antwoord terug ({', '.join(sorted(e))}...): raadbaar zonder kennis? herschrijf als dat zo is")

    vast = sum(bool(VAST.search(t)) for t in o.values()) >= len(o) - 1
    lengte = {k: woorden(t) for k, t in o.items()}
    langste_goed = False
    if o and v["goed"] in o and not vast:
        g = lengte[v["goed"]]
        rest = [n for k, n in lengte.items() if k != v["goed"]]
        if rest:
            langste_goed = g > max(rest)
            gem = sum(rest) / len(rest)
            if g >= 1.5 * max(rest) and g - max(rest) >= 4:
                fout.append(f"goed antwoord springt eruit: {g} woorden, de rest max {max(rest)}")
            elif langste_goed and g - max(rest) >= 3:
                let_op.append(f"goed antwoord is duidelijk het langst ({g} tegen max {max(rest)} woorden)")
            if gem and g <= 0.5 * gem and gem - g >= 4:
                let_op.append(f"goed antwoord is opvallend kort ({g} tegen gemiddeld {gem:.0f} woorden)")
        kort, lang = min(lengte.values()), max(lengte.values())
        if lang >= 3 * max(kort, 1) and lang - kort >= 8:
            let_op.append(f"opties erg ongelijk van lengte ({kort} tot {lang} woorden)")
    return fout, let_op, langste_goed, vast


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    n_opties = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    with open(sys.argv[1], encoding="utf-8") as f:
        ruw = json.load(f)
    if isinstance(ruw, dict):
        ruw = ruw.get("vragen") or ruw.get("questions") or []
    vragen = [normaliseer(v, i) for i, v in enumerate(ruw)]

    n_fout = 0
    langste = 0
    telbaar = 0
    for v in vragen:
        fout, let_op, lg, vast = keur(v, n_opties)
        if not vast and v["goed"] in v["opties"]:
            telbaar += 1
            langste += lg
        if fout or let_op:
            print(f"Vraag {v['nr']}:")
            for p in fout:
                print(f"  FOUT    {p}")
            for p in let_op:
                print(f"  LET OP  {p}")
        n_fout += bool(fout)

    print()
    print(f"REEKS: {len(vragen)} vragen, {n_fout} af te keuren")
    letters = Counter(v["goed"] for v in vragen if v["goed"])
    verdeling = "  ".join(f"{chr(65 + k)}:{letters.get(chr(65 + k), 0)}" for k in range(n_opties))
    print(f"  letters goed antwoord: {verdeling}")
    reeks_fout = False
    if len(vragen) >= 8:
        verwacht = len(vragen) / n_opties
        if max(letters.values(), default=0) > verwacht * 1.75 + 1:
            print("  FOUT    één letter komt veel te vaak voor: verdeel opnieuw")
            reeks_fout = True
        ontbreekt = [chr(65 + k) for k in range(n_opties) if letters.get(chr(65 + k), 0) == 0]
        if ontbreekt:
            print(f"  LET OP  letter(s) {', '.join(ontbreekt)} nooit goed")
    reeks_patroon = "".join(v["goed"] for v in vragen)
    if re.search(r"(.)\1\1\1", reeks_patroon):
        print("  LET OP  vier keer achter elkaar dezelfde letter")
    if telbaar >= 5:
        pct = 100 * langste / telbaar
        kans = 100 / n_opties
        print(f"  goed antwoord is het langst: {langste}/{telbaar} ({pct:.0f}%, eerlijk is rond {kans:.0f}%)")
        if pct > kans + 20:
            print("  FOUT    'kies het langste antwoord' werkt bij deze reeks: maak afleiders even lang")
            reeks_fout = True
    status = "AFGEKEURD" if (n_fout or reeks_fout) else "GOEDGEKEURD"
    print(f"OORDEEL: {status}")
    if status == "GOEDGEKEURD":
        # zonder deze regel eindigde het model soms met "ik controleer nog even" en kreeg de student geen vragen
        print(f"NU DOEN: stuur alle {len(vragen)} vragen in je volgende bericht, zonder de goede letters.")
    sys.exit(1 if status == "AFGEKEURD" else 0)


if __name__ == "__main__":
    main()
