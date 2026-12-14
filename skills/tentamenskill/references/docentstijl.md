# Docentstijl: vragen laten lijken op de echte toets

Lees dit als de student echte vragen van de docent deelt, zoals een vrijgegeven oude toets of een officiële oefentoets. Dat is het beste materiaal dat er is: een oefenvraag is pas goed als je hem niet kunt onderscheiden van een vraag van de docent.

Soms is er alleen een lijstje onderwerpen dat medestudenten zich herinneren. Gebruik dat om te bepalen wat je vraagt, niet hoe je het vraagt.

## Stap 1: stijlprofiel maken

Lees alle echte vragen en schrijf dit profiel kort uit in de chat (de student kan het bewaren of in de projectkennis zetten):

```
DOCENTSTIJL <vak>
bron: <wat geüpload, hoeveel vragen, jaar>
vorm: <meerkeuze/open, aantal opties, aantal vragen, tijd>
lengte vraagstam: <gemiddeld aantal woorden, kort/casus>
niveau: <% kennis / toepassen / analyseren>
vaste formuleringen: <bv. "Welke uitspraak is juist?", "Vanuit het hoorcollege:", NIET in hoofdletters>
stellingvragen: <ja/nee, hoe vaak, welke antwoordvorm>
afleiders: <hoe ze gemaakt zijn: verwisselde begrippen, omgekeerd, waar-maar-niet-hier>
lengte goed antwoord: <net zo lang als de rest / vaak langst / vaak kortst>
waar vragen vandaan komen: <boek/hoorcollege/werkgroep, en welk aandeel>
let op: <eigenaardigheden: dubbele ontkenning, getallen, figuren, Engelse termen>
```

Tel waar het kan in plaats van te schatten. Kun je code draaien en heb je de vragen als tekst, zet ze dan in het formaat van `scripts/keur_vragen.py` en draai het script: de regel "goed antwoord is het langst" laat zien of de docent zelf een lengtepatroon heeft.

## Stap 2: nieuwe vragen in die stijl

- Volg het profiel boven de algemene regels in `vraagkwaliteit.md`. Vraagt de docent vooral kennis in korte zinnen, doe dat dan ook: het doel is de echte toets, niet een ideale toets.
- Eén uitzondering: neem geen vormfouten over die punten weggeven. Is bij de docent het goede antwoord vaak het langste, zeg dat dan tegen de student als tentamentip, maar bouw het niet in je oefenvragen (anders traint dat gokken in plaats van de stof).
- Stel nooit een echte oude vraag letterlijk opnieuw als nieuwe oefenvraag; varieer de casus. Een oude toets in tentamenmodus afnemen zoals hij is, mag wel als de student dat wil.

## Stap 3: ijken

Heeft de student al een cijfer gehaald op een deeltoets, dan kun je de voorspelling testen: laat de student een proeftentamen over die stof maken zonder te spieken, reken het cijfer uit met `scripts/cijfer.py` en vergelijk het met het echte cijfer. Zit het meer dan een punt ernaast, dan zijn je vragen waarschijnlijk te makkelijk of te moeilijk. Pas het niveau aan en zeg wat je veranderd hebt.
