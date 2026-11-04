<img src="../assets/blitz-logo.png" alt="Blitz" width="160">

# Azure – PostgreSQL-database

*Hoort bij [laag 0](../opdrachten/laag-0-werkplek.md#02-azure-account-en-database) · ± 45 minuten, plus 5–10 minuten wachten*

Je maakt een **Azure Database for PostgreSQL – Flexible Server** aan. Dat is een PostgreSQL-server die Microsoft voor je beheert: updates, backups en beschikbaarheid regelt Azure. Jij maakt er alleen databases en tabellen in.

> **Blijf binnen de gratis limieten.** Met je gratis account is één server **12 maanden gratis** als je **Burstable B1ms** kiest met **maximaal 32 GB opslag**. De portal toont tijdens het aanmaken toch een *Estimated cost per month*. Dat klopt: je wordt niet belast zolang je binnen de limieten blijft.

---

## Stap 1 – Server aanmaken

1. Ga naar [portal.azure.com](https://portal.azure.com) → **Create a resource** → categorie **Databases** → **Azure Database for PostgreSQL flexible server** → **Create**.

### Tabblad *Basics*

| Veld | Waarde | Waarom |
|---|---|---|
| Subscription | je subscription | |
| Resource group | `rg-netflix` | |
| Server name | `netflix-db-<jouwnaam>` | Moet wereldwijd uniek zijn. Wordt `netflix-db-<jouwnaam>.postgres.database.azure.com`. |
| Region | **West Europe** | Zie [valkuilen](#valkuilen) als dit niet mag. |
| PostgreSQL version | de **nieuwste** die wordt aangeboden | |
| Workload type | **Development** | Kiest automatisch de goedkope Burstable-reeks. |
| Availability zone | No preference | |
| High availability | **Disabled** | Een tweede standby-server kost extra en is niet gratis. |
| Authentication method | **PostgreSQL authentication only** | Inloggen met gebruikersnaam en wachtwoord. |
| Admin username | `netflixadmin` | Mag niet met `pg_` beginnen. |
| Password | sterk wachtwoord | Bewaar het in een wachtwoordmanager. Het komt **nooit** in git. |

### *Configure server* (compute en opslag)

Klik op **Configure server** en controleer elk veld. De standaardwaarden kunnen afwijken, dus loop ze echt na:

| Veld | Waarde |
|---|---|
| Compute tier | **Burstable** |
| Compute size | **Standard_B1ms** (1 vCore, 2 GiB) |
| Storage type | **Premium SSD** (niet *Premium SSD v2*) |
| Storage size | **32 GiB** |
| Storage autogrow | **uit** |
| Backup retention period | 7 dagen |
| Backup redundancy | Locally redundant |

Kies **Save**.

### Tabblad *Networking*

> Deze keuze kun je **later niet meer wijzigen**. Kies dus goed.

| Veld | Waarde |
|---|---|
| Connectivity method | **Public access (allowed IP addresses)** |
| Allow public access to this resource through the internet using a public IP address | **aan** |
| Firewall rules | klik **+ Add current client IP address** |
| Allow public access from any Azure service within Azure to this server | **uit** |

### Afronden

1. Sla de tabbladen *Security* en *Tags* over.
2. **Review + create** → controleer of de geschatte kosten over **B1ms** en **32 GiB** gaan → **Create**.
3. Het aanmaken duurt **5 tot 10 minuten**. Kies daarna **Go to resource**.
4. Noteer op de **Overview**-pagina de **Server name** (het *endpoint*) en de **Administrator login**.

---

## Stap 2 – Verbinden met DBeaver

1. Open DBeaver → **New Database Connection** → **PostgreSQL**.
2. Vul in:

| Veld | Waarde |
|---|---|
| Host | `netflix-db-<jouwnaam>.postgres.database.azure.com` |
| Port | `5432` |
| Database | `postgres` |
| Username | `netflixadmin` |
| Password | je wachtwoord |

3. Ga naar het tabblad **SSL** → zet **Use SSL** aan en kies **SSL mode: require**. Azure accepteert geen onversleutelde verbindingen.
4. **Test Connection**. Werkt het? Kies **Finish**.

## Stap 3 – Een eigen database maken

De server heeft standaard een database `postgres`. Maak er een voor de app. Open een SQL-editor in DBeaver en voer uit:

```sql
CREATE DATABASE netflix;
```

Pas daarna je verbinding in DBeaver aan, zodat die `netflix` gebruikt in plaats van `postgres`. Daar komen straks je tabellen te staan.

## Stap 4 – Verbinding in .env

De app heeft je wachtwoord nodig om te verbinden. Dat zet je **niet** in je code, want code komt in git terecht. Daarom gebruik je een `.env`-bestand: dat blijft op je laptop en staat in `.gitignore`.

Klik in PyCharm met rechts op de hoofdmap van je project en maak via **New** → **File** een nieuw bestand met de naam `.env`. Let op de punt aan het begin. Vul in:

```
DB_HOST=netflix-db-<jouwnaam>.postgres.database.azure.com
DB_PORT=5432
DB_NAME=netflix
DB_USER=netflixadmin
DB_PASSWORD=<wachtwoord>
```

- `app/config.py` leest deze waarden in. Bekijk hoe dat werkt.
- `app/database.py` gebruikt ze om met Peewee te verbinden, met `sslmode="require"`.
- `env.example` staat wel in git, maar zonder echte waarden. Zo weet iemand anders welke instellingen nodig zijn.

---

## Mijn IP-adres is veranderd

Werk je op een ander netwerk (thuis, op kantoor, via een hotspot), dan heb je een ander publiek IP-adres en blokkeert de firewall je.

1. Ga in de portal naar je PostgreSQL-server → **Settings** → **Networking**.
2. Kies **+ Add current client IP address**. De portal vult je huidige IP-adres zelf in.
3. **Save**. Het kan een minuut duren voordat de regel werkt.

Ruim oude regels af en toe op. Elke regel is een deur die openstaat.

---

## Valkuilen

| Je ziet | Oorzaak | Oplossing |
|---|---|---|
| *“The location is restricted for provisioning of flexible servers”* | Je subscription mag in die regio geen PostgreSQL aanmaken | Kies **North Europe** of **Sweden Central** |
| *Connection timed out* | Je IP staat niet in de firewall | Zie [Mijn IP-adres is veranderd](#mijn-ip-adres-is-veranderd) |
| *no pg_hba.conf entry … no encryption* | Verbinding zonder SSL | Zet SSL mode op **require** in DBeaver, of controleer `sslmode` in `app/database.py` |
| *password authentication failed* | Verkeerde gebruikersnaam of wachtwoord | Controleer je `.env`, of reset het wachtwoord via **Overview** → **Reset password** |
| *database "netflix" does not exist* | Stap 3 is niet gedaan, of je `DB_NAME` klopt niet | Maak de database aan of controleer je `.env` |
| Onverwachte kosten | Andere SKU, meer dan 32 GiB of HA aan | Controleer **Settings** → **Compute + storage** |

## Bronnen

- [Quickstart: PostgreSQL Flexible Server aanmaken](https://learn.microsoft.com/en-us/azure/postgresql/configure-maintain/quickstart-create-server)
- [PostgreSQL gratis via je Azure free account](https://learn.microsoft.com/en-us/azure/postgresql/flexible-server/how-to-deploy-on-azure-free-account)
- [Python en Azure PostgreSQL](https://learn.microsoft.com/en-us/azure/postgresql/flexible-server/connect-python)

---

[← Account aanmaken](01-account-aanmaken.md) · [Laag 0 – Werkplek →](../opdrachten/laag-0-werkplek.md)
