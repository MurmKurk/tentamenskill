# Tentamenskill

Een gratis skill voor Claude (ook te gebruiken in ChatGPT) die je helpt oefenen voor je tentamen. Je geeft hem je eigen slides of samenvatting, en hij stelt vragen zoals op een echte universitaire toets.

Werkt voor elk vak. Je hebt een Claude-account nodig, of ChatGPT als jouw abonnement skills heeft (zie [installeren](#installeren)).

**English:** this repo has two skills. `tentamenskill` is for Dutch speaking students, `exam-coach` is the English version. Both write exam-style questions from your own course material, check your answers with an explanation, bring your mistakes back later and keep your progress between chats. To install in Claude or ChatGPT, download [exam-coach.zip](https://github.com/MurmKurk/tentamenskill/releases/latest/download/exam-coach.zip) and follow the steps below, in the same way as for the Dutch zip. In Claude Code both skills install together and Claude picks the one that matches your language.

## Wat hij doet

- Stelt vragen uit **jouw stof** en zegt erbij waar het antwoord staat.
- Legt bij een fout uit waarom jouw keuze niet klopt.
- Laat onderwerpen die fout gingen later terugkomen, met een andere vraag.
- Maakt een volledig proeftentamen en schat daarna je cijfer, met gokcorrectie.
- Keurt zijn eigen meerkeuzevragen met een script, zodat je het goede antwoord niet herkent aan de lengte.
- Sluit af met een kort voortgangsblok. Plak dat in je volgende chat en je gaat verder waar je was.

## Installeren

Kies waar je mee werkt. Het kost een paar minuten.

### Claude (app of claude.ai)

1. Download [tentamenskill.zip](https://github.com/MurmKurk/tentamenskill/releases/latest/download/tentamenskill.zip) (Nederlands) of [exam-coach.zip](https://github.com/MurmKurk/tentamenskill/releases/latest/download/exam-coach.zip) (English). Niet uitpakken.
2. Open Claude en ga naar **Settings > Capabilities**. Zet **Code execution and file creation** aan.
3. Ga naar [claude.ai/plugins](https://claude.ai/plugins). Klik op **Add** en dan op **Upload plugin**. Kies het zipbestand.
4. Klaar. Typ in een nieuwe chat bijvoorbeeld `overhoor me`.

Zie je **Customize** in de zijbalk in plaats van **Plugins**? Ga dan naar [Customize > Skills](https://claude.ai/customize/skills), klik op **+**, dan **Create skill** en **Upload a skill**.

Dit werkt ook met een gratis account.

### ChatGPT

1. Download [tentamenskill.zip](https://github.com/MurmKurk/tentamenskill/releases/latest/download/tentamenskill.zip) (Nederlands) of [exam-coach.zip](https://github.com/MurmKurk/tentamenskill/releases/latest/download/exam-coach.zip) (English). Niet uitpakken.
2. Klik in ChatGPT in de zijbalk op **Plugins**. Open het tabblad **Skills**.
3. Klik op **Add** en kies **Upload from your computer**. Kies het zipbestand.
4. ChatGPT scant de skill eerst. Daarna staat hij bij **Installed** en gebruikt ChatGPT hem zelf als het past.

Let op: volgens de [OpenAI-helppagina](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) is dit er voor Business, Enterprise, Healthcare en Edu. Voor Free, Go, Plus en Pro staat er niets. Zie je geen **Skills** onder **Plugins**, dan heb je het niet. Op een universiteitsaccount moet de beheerder uploaden soms eerst aanzetten. Ik heb dit zelf niet in ChatGPT getest: de tests liepen in Claude.

**Geen Skills in je ChatGPT?** Open [SKILL.md](skills/tentamenskill/SKILL.md), kopieer de tekst en plak die als eerste bericht in een nieuwe chat. Of zet hem bij de instructies van een project. Het script dat de vragen keurt werkt dan niet, dus hij is minder streng op het raden van antwoorden.

### Claude Code

```
/plugin marketplace add MurmKurk/tentamenskill
/plugin install tentamenskill@tentamenskill
```

### Andere agents (Codex, Cursor)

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

Getest in Claude Code met Sonnet 5.5, op zelfgeschreven voorbeeldstof voor economie, celbiologie en leren en geheugen. De tests staan in [`evals`](evals). Wat opviel:

- Zonder skill stond de antwoordsleutel onder het proeftentamen. Met skill krijg je die pas na je antwoorden.
- Meerkeuze: 10 van de 10 proeftentamens kwamen compleet en goedgekeurd door het script terug, ook met 3 opties en in het Engels. Het nakijken telde 6 van de 6 keer goed.
- Open vragen: ongeveer 85 tot 90% van de controlepunten. Het modelantwoord is nog wel eens langer dan de 4 zinnen die de skill vraagt.
- Het is een kleine test op een paar vakken. Of je er een hoger cijfer mee haalt, is niet onderzocht. ChatGPT is niet getest.

## Goed om te weten

- Claude kan fouten maken. Twijfel je over een antwoord, kijk dan in je stof: de vindplaats staat erbij.
- Het cijfer is een schatting. De echte cesuur staat in je studiehandleiding. Geef die door, dan rekent hij daarmee.
- Upload alleen stof die je mag gebruiken. Sommige uitgevers en docenten staan uploaden niet toe.
- Bedoeld om te oefenen, niet om te gebruiken tijdens een toets die meetelt.

## Zelf aanpassen

De Nederlandse skill staat in [`skills/tentamenskill`](skills/tentamenskill), de Engelse in [`skills/exam-coach`](skills/exam-coach). `SKILL.md` is gewone tekst, dus je kunt hem zo veranderen. De voorbeeldstof in `evals` is zelf geschreven.

```
python3 tests/test_scripts.py
claude plugin eval . --scaffold --allow-tools Bash Write Edit
```

Foutje gevonden of een idee? Maak een [issue](https://github.com/MurmKurk/tentamenskill/issues) aan.

## Licentie

[MIT](LICENSE). Gratis te gebruiken, aan te passen en te delen.

Dit is geen officieel product van Anthropic of van een universiteit.
