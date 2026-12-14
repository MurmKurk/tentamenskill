"""Draaien: python3 tests/test_scripts.py"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "skills/tentamenskill/scripts"))
from cijfer import cesuur, cijfer
from keur_vragen import keur, normaliseer


def vraag(opties, goed="A", tekst="Welk begrip past hier?"):
    return normaliseer({"vraag": tekst, "opties": opties, "goed": goed}, 0)


assert cesuur(40) == 25
assert cijfer(25, 40) == 5.5
assert cijfer(0, 40) == 1 and cijfer(40, 40) == 10
assert cijfer(16, 24, grens=16) == 5.5 and cijfer(20, 24, grens=16) == 7.8
assert cijfer(40, 40, kennis=1) == 5.5  # cesuur = alles goed, mag niet delen door nul

fout, let_op, _, _ = keur(vraag(["osmose", "diffusie", "symport", "antiport"]), 4)
assert not fout and not let_op
assert keur(vraag(["osmose", "osmose", "symport", "antiport"]), 4)[0]
assert keur(vraag(["osmose", "diffusie", "symport", "alle bovenstaande"]), 4)[0]
assert keur(vraag(["osmose", "diffusie", "symport"]), 4)[0]
assert not keur(vraag(["osmose", "diffusie", "symport"]), 3)[0]
assert keur(vraag(["osmose", "diffusie", "symport", "antiport"], goed="E"), 4)[0]
lang = "water gaat netto naar de kant met de meeste opgeloste stof"
assert keur(vraag([lang, "diffusie", "symport", "antiport"]), 4)[0]
print("ok")
