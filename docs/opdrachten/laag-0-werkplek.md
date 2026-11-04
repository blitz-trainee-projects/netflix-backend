<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Laag 0 – Werkplek

*Basis*

**Leerdoel:** je hebt een werkende ontwikkelomgeving, een eigen database in Azure en je begrijpt waarom wachtwoorden niet in je code horen.

**Eindresultaat:** het skelet draait op je laptop, is verbonden met je database in Azure en je hebt je eerste pull request geopend.

**Branch:** `laag-0-werkplek`

---

## 0.1 Tools installeren

### Opdracht

Je hebt geen terminal nodig. **Git en PyCharm staan al op je laptop.** Download de rest via de links in deze tabel en installeer ze met de standaardinstellingen. Download software nooit via een andere site of advertentie.

| Tool | Waarvoor | Download |
|---|---|---|
| Python 3.13 | De taal waarin je bouwt | [Installer voor Windows](https://www.python.org/ftp/python/3.13.17/python-3.13.17-amd64.exe) |
| Postman | Je API aanroepen | [postman.com](https://www.postman.com/downloads/) |
| DBeaver | In je database kijken | [dbeaver.io](https://dbeaver.io/download/). Kies bij de Community Edition onder Windows **x86** → **EXE**. |

**Let op bij Python.** Vink in het eerste scherm van de installer **Add python.exe to PATH** aan, en kies daarna **Install Now**.

**AI-suggesties uit.** Druk in PyCharm op `Ctrl+Alt+S`, ga naar **Editor** → **General** → **Inline Completion** en zet de suggesties daar uit. De gewone aanvulling van namen mag aan blijven.

**GitHub.** Maak een gratis account op [github.com](https://github.com) als je dat nog niet hebt.

### Klaar als

- [ ] PyCharm, Postman en DBeaver starten.
- [ ] Je hebt een GitHub-account.
- [ ] AI-suggesties staan uit, zie [Werken met AI](00-introductie.md#werken-met-ai).

---

## 0.2 Azure-account en database

### Opdracht

Je database draait vanaf het begin in de cloud. Zo leer je meteen hoe een echte verbinding werkt, met een server, firewall en versleuteling.

1. Lees [Azure – de basis](../azure/00-azure-basis.md).
2. Maak je [account en resource group](../azure/01-account-aanmaken.md) aan en zet een budget-alert.
3. Maak je [PostgreSQL-server en database](../azure/02-postgresql.md) aan en verbind met DBeaver.

### Klaar als

- [ ] De resource group `rg-netflix` staat in Azure, met een budget-alert.
- [ ] DBeaver is verbonden met de database `netflix`.
- [ ] Je kunt uitleggen wat een subscription, resource group en resource zijn.
- [ ] Je kunt uitleggen waarom je IP-adres in de firewall moet staan.

---

## 0.3 Skelet starten

### Opdracht

1. Clone in PyCharm de repository die je trainer heeft klaargezet, met [stap 1 van de handleiding](../git/00-git-in-pycharm.md#stap-1--repository-clonen).
2. Maak de branch `laag-0-werkplek`, met [stap 2](../git/00-git-in-pycharm.md#stap-2--een-branch-maken).
3. Volg [Lokaal starten](../../README.md#lokaal-starten).
4. Vul je `.env` in met [deze stap](../azure/02-postgresql.md#stap-4--verbinding-in-env).
5. Open `http://127.0.0.1:8000/plans` in je browser. Je ziet drie abonnementen.
6. Open `http://127.0.0.1:8000/docs`. Deze pagina maakt FastAPI automatisch. Handig als overzicht, maar in dit traject test je met Postman.
7. Zoek in DBeaver de tabel `subscriptionplan` en bekijk de drie rijen.

### Klaar als

- [ ] `/plans` geeft drie abonnementen.
- [ ] Je ziet dezelfde gegevens in DBeaver.
- [ ] PyCharm toont je `.env` niet in het venster **Commit**. Je kunt uitleggen waarom.
- [ ] Je kunt uitleggen wat een virtual environment is en waarom je er een gebruikt.

---

## 0.4 Maak het stuk

### Opdracht

Fouten herkennen is minstens zo leerzaam als code schrijven. Doe dit één voor één. Noteer welke fout je krijgt en herstel het daarna.

1. Verander het wachtwoord in je `.env` in iets verkeerds en start de app opnieuw.
2. Haal je IP-adres uit de firewall in Azure en start de app opnieuw. Na 10 seconden geeft de app het op.
3. Haal `DB_HOST` weg uit je `.env` en start de app opnieuw.

Stop de app steeds met `Ctrl+F2` en start die met `Shift+F10`. De fout staat in het venster **Run** onderin. Lees van onderaf: daar staat de echte oorzaak.

### Klaar als

- [ ] Je hebt voor elke fout genoteerd wat je zag en wat de oorzaak was.
- [ ] De app werkt weer.

---

## 0.5 Eerste pull request

### Opdracht

Je eerste pull request is klein, zodat je het proces leert zonder dat de code in de weg zit.

1. Zet in de `README.md` onder **Lokaal starten** een kopje **Mijn fouten en oplossingen** met wat je bij 0.4 hebt genoteerd.
2. [Commit en push](../git/00-git-in-pycharm.md#stap-3--committen-en-pushen) je branch in PyCharm.
3. [Open een pull request](../git/00-git-in-pycharm.md#stap-4--pull-request-openen) naar `main` en vraag je trainer als reviewer.

### Klaar als

- [ ] De pull request staat open en bevat alleen je `README.md`. Je `.env` en `.venv` zitten er niet bij.
- [ ] Je kunt uitleggen wat een commit, branch en pull request zijn.

---

## Oplevering laag 0

- **Pull request** met je aangevulde README.
- **Demo:** laat zien dat `/plans` werkt en dat de gegevens in Azure staan.
- **Vragen die je in de demo kunt verwachten:**
  - “Waar draait je database, en hoe komt je laptop daar?”
  - “Wat gebeurt er als je `.env` in git terechtkomt?”
  - “Je gaat op een ander netwerk werken en de verbinding valt weg. Wat is er aan de hand?”
  - “Wat kost je database, en wanneer gaat dat veranderen?”

---

[← Introductie](00-introductie.md) · [Laag 1 – Postman en het skelet →](laag-1-postman-en-skelet.md)
