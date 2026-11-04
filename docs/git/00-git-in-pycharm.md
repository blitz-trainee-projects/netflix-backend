<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Git in PyCharm

*Hoort bij [laag 0](../opdrachten/laag-0-werkplek.md#03-skelet-starten) en alle lagen daarna*

> **Gecontroleerd op 4 november 2026** aan de hand van de documentatie van [PyCharm](https://www.jetbrains.com/help/pycharm/commit-and-push-changes.html) en [GitHub](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request). Ziet een scherm er anders uit, volg dan de officiële documentatie en meld het aan je trainer.

**Git** houdt elke wijziging in je code bij. **GitHub** is de website waar je code online staat. In **PyCharm** zit Git ingebouwd, dus je hoeft geen commando's te typen.

## Begrippen

| Begrip | Wat is het? | In dit traject |
|---|---|---|
| **Repository** | De map met je project en de hele geschiedenis ervan | Je Netflix-backend |
| **Clone** | Een kopie van de repository op je laptop | Doe je één keer |
| **Branch** | Een eigen lijn waarop je werkt, zonder `main` te raken | Eén per laag |
| **Commit** | Een opgeslagen stap met een korte beschrijving | Na elk afgerond stukje werk |
| **Push** | Je commits naar GitHub sturen | Doe je regelmatig |
| **Pull request** | Het verzoek om je branch samen te voegen met `main` | Eén per laag |
| **Merge** | Je branch daadwerkelijk samenvoegen | Na de review |

---

## Stap 1 – Repository clonen

1. Kies in PyCharm **Git** → **Clone**. Zie je het menu **Git** niet, kies dan **VCS** → **Get from Version Control**. Sta je op het welkomstscherm, kies dan **Clone Repository**.
2. Kies links **GitHub** en klik op **Log In via GitHub**. Log in via je browser.
3. Kies je repository uit de lijst.
4. Kies bij **Directory** een map op je laptop en klik op **Clone**.
5. Klik op **Yes** als PyCharm vraagt of het een project moet openen.

## Stap 2 – Een branch maken

Doe dit aan het begin van elke laag, vanaf een bijgewerkte `main`.

1. Klik bovenin op de naam van je huidige branch.
2. Kies **New Branch**.
3. Vul de naam in, bijvoorbeeld `laag-2-films`. Laat **Checkout branch** aangevinkt en klik op **Create**.

## Stap 3 – Committen en pushen

1. Open het venster **Commit** met `Alt+0`. Daar zie je alle gewijzigde bestanden.
2. Bekijk wat er veranderd is: dubbelklik op een bestand. Vink uit wat er niet bij hoort. Nieuwe bestanden staan onder **Unversioned Files**: die moet je zelf aanvinken.
3. Schrijf in het Engels wat je gedaan hebt, bijvoorbeeld: `Add movie repository`.
4. Klik op **Commit and Push** (`Ctrl+Alt+K`) en daarna in het volgende venster op **Push**.

Vraagt PyCharm bij je eerste commit om je naam en e-mailadres, vul die dan in. Ze komen bij je commits te staan.

Commit in kleine stappen: dat maakt je werk makkelijker te reviewen en terug te draaien.

## Stap 4 – Pull request openen

1. Zorg dat alles gecommit en gepusht is.
2. Open je repository op [github.com](https://github.com). Klik op **Compare & pull request**. Staat die knop er niet, ga dan naar **Pull requests** → **New pull request** en kies je branch.
3. Controleer of **base** op `main` staat.
4. Vul een titel en een korte beschrijving in: wat heb je gebouwd en welke regels uit het MVP vallen eronder?
5. Klik op **Create pull request** en vraag je trainer als reviewer.

Krijg je feedback? Pas de code aan, commit en push opnieuw. De pull request werkt zichzelf bij.

## Stap 5 – Na de merge

1. Is je pull request gemerged, klik dan bovenin op de naam van je branch.
2. Kies onder **Local Branches** `main` en daarna **Checkout and Update**. Nu heb je de nieuwste code.
3. Begin de volgende laag met [stap 2](#stap-2--een-branch-maken).

---

## Valkuilen

| Je ziet | Oorzaak | Oplossing |
|---|---|---|
| `.env` of `.venv` staat bij je wijzigingen | `.gitignore` ontbreekt of is aangepast | Commit niets en vraag je trainer om hulp |
| Je hebt op `main` gewerkt, maar nog niet gecommit | Je bent vergeten een branch te maken | Maak nu een branch. Je wijzigingen gaan mee. |
| Je repository staat niet in de lijst | Je hebt nog geen toegang, of je bent met een ander account ingelogd | Vraag je trainer om toegang |

## Bronnen

- [GitHub-project clonen in PyCharm](https://www.jetbrains.com/help/pycharm/manage-projects-hosted-on-github.html)
- [Branches in PyCharm](https://www.jetbrains.com/help/pycharm/manage-branches.html)
- [Committen en pushen in PyCharm](https://www.jetbrains.com/help/pycharm/commit-and-push-changes.html)
- [Pull request maken op GitHub](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request)

---

[← Laag 0 – Werkplek](../opdrachten/laag-0-werkplek.md)
