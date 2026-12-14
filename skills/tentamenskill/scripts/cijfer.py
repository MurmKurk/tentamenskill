#!/usr/bin/env python3
"""Cijfer bij een meerkeuzetoets met gokcorrectie (Nederlandse universitaire praktijk).

Gebruik:  python scripts/cijfer.py <goed> <aantal vragen> [opties=4] [kennis=0.5] [--cesuur 16]

Cesuur (grens voor een 5,5) = gokscore + kennis x (aantal - gokscore).
Met 4 opties en kennis 0,5 is dat 62,5% goed. Onder de cesuur loopt het
cijfer lineair van 1 naar 5,5, erboven van 5,5 naar 10.
Universiteiten wijken soms af (kennis 0,55 of 0,6, of de eerste voldoende
op een 6). Is de echte cesuur bekend, geef die dan mee met --cesuur:
het aantal goede antwoorden voor een 5,5.
"""
import argparse


def cesuur(n, opties=4, kennis=0.5):
    gok = n / opties
    return gok + kennis * (n - gok)


def cijfer(goed, n, opties=4, kennis=0.5, grens=None):
    if n <= 0:
        return 1.0
    c = cesuur(n, opties, kennis) if grens is None else grens
    if goed <= c:
        r = 1 + 4.5 * (goed / c)
    else:
        r = 5.5 + 4.5 * ((goed - c) / (n - c))
    return round(max(1.0, min(10.0, r)), 1)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("goed", type=int)
    p.add_argument("aantal", type=int)
    p.add_argument("opties", type=int, nargs="?", default=4)
    p.add_argument("kennis", type=float, nargs="?", default=0.5)
    p.add_argument("--cesuur", type=float)
    a = p.parse_args()
    goed, n, opties, kennis, grens = a.goed, a.aantal, a.opties, a.kennis, a.cesuur
    if not 0 <= goed <= n or n < 1 or opties < 2 or (grens is not None and not 0 < grens <= n):
        p.error("deze aantallen kloppen niet")
    c = cesuur(n, opties, kennis) if grens is None else grens
    print(f"{goed} van {n} goed ({100 * goed / n:.0f}%)")
    print(f"cijfer: {cijfer(goed, n, opties, kennis, grens):.1f}".replace(".", ","))
    print(f"cesuur: {c:.1f} goed voor een 5,5 (gokscore {n / opties:.1f})".replace(".", ","))
    nodig = next((g for g in range(n + 1) if cijfer(g, n, opties, kennis, grens) >= 5.5), n)
    print(f"voldoende vanaf: {nodig} goed")


if __name__ == "__main__":
    main()
