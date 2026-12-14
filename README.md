# Tentamenskill

Een gratis skill voor Claude die je helpt oefenen voor je tentamen. Je geeft hem je eigen slides of samenvatting, en hij stelt vragen zoals op een echte universitaire toets.

Werkt voor elk vak. Je hebt alleen een Claude-account nodig.

*English: an exam practice coach for university students. It writes exam-style questions from your own course material. The instructions are in Dutch, but it answers in English if you or your slides do.*

## Wat hij doet

- Stelt vragen uit **jouw stof** en zegt erbij waar het antwoord staat.
- Legt bij een fout uit waarom jouw keuze niet klopt.
- Laat onderwerpen die fout gingen later terugkomen, met een andere vraag.
- Maakt een volledig proeftentamen en schat daarna je cijfer, met gokcorrectie.
- Keurt zijn eigen meerkeuzevragen met een script, zodat je het goede antwoord niet herkent aan de lengte.
- Sluit af met een kort voortgangsblok. Plak dat in je volgende chat en je gaat verder waar je was.

## Installeren

### In de Claude-app of op claude.ai

1. Download [tentamenskill.zip](https://github.com/MurmKurk/tentamenskill/releases/latest/download/tentamenskill.zip). Niet uitpakken.
2. Zet in Claude onder **Settings > Capabilities** het uitvoeren van code aan (*Code execution and file creation*).
3. Ga naar [claude.ai/plugins](https://claude.ai/plugins), klik op **Add** en dan **Upload plugin**, en kies het zipbestand.

Zie je **Customize** in de zijbalk in plaats van Plugins? Ga dan naar [Customize > Skills](https://claude.ai/customize/skills), klik op **+**, dan **Create skill** en **Upload a skill**.

Het werkt ook met een gratis account.

### In Claude Code

```
/plugin marketplace add MurmKurk/tentamenskill
/plugin install tentamenskill@tentamenskill
```

### In andere agents

Voor Codex, Cursor en andere agents die skills ondersteunen:

```
npx skills add MurmKurk/tentamenskill
```

## Gebruiken

Upload je slides, samenvatting of studiehandleiding en typ wat je wilt. Bijvoorbeeld:

- `overhoor me over week 3`
- `maak een proeftentamen van 20 vragen, 3 opties`
- `ik snap elasticiteit niet, leg uit`
- `ik heb morgen toets, wat moet ik eerst doen?`

Tip: maak per vak een project in Claude en zet je stof daarin. Dan hoef je het niet elke keer te uploaden.

## Getest

Getest in Claude Code met Sonnet 5.5, op zelfgeschreven voorbeeldstof voor economie en celbiologie. Wat opviel:

- Zonder skill stond de antwoordsleutel onder het proeftentamen. Met skill krijg je die pas na je antwoorden.
- In de laatste testronde kwamen 10 van de 10 proeftentamens compleet en goedgekeurd door het script terug, ook met 3 opties en in het Engels.
- Of je er een hoger cijfer mee haalt, is niet onderzocht.

## Goed om te weten

- Claude kan fouten maken. Twijfel je over een antwoord, kijk dan in je stof: de vindplaats staat erbij.
- Het cijfer is een schatting. De echte cesuur staat in je studiehandleiding. Geef die door, dan rekent hij daarmee.
- Upload alleen stof die je mag gebruiken. Sommige uitgevers en docenten staan uploaden niet toe.
- Bedoeld om te oefenen, niet om te gebruiken tijdens een toets die meetelt.

## Zelf aanpassen

De hele skill staat in [`skills/tentamenskill`](skills/tentamenskill). `SKILL.md` is gewone tekst, dus je kunt hem zo veranderen. De voorbeeldstof in `evals` is zelf geschreven.

```
python3 tests/test_scripts.py
claude plugin eval . --scaffold --allow-tools Bash Write Edit
```

Foutje gevonden of een idee? Maak een [issue](https://github.com/MurmKurk/tentamenskill/issues) aan.

## Licentie

[MIT](LICENSE). Gratis te gebruiken, aan te passen en te delen.

Dit is geen officieel product van Anthropic of van een universiteit.
