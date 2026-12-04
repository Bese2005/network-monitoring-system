# Network Monitoring System

## 1. Om prosjektet

Network Monitoring System er et prosjekt som bruker en Raspberry Pi til å overvåke registrerte enheter i et nettverk.

Målet er å gjøre det enklere for en IT-administrator å se hvilke enheter som svarer på nettverket, og hvilke som ikke svarer.

Systemet bruker IP-adresser og ping for å kontrollere om enhetene svarer.

## 2. Teknologier

Prosjektet bruker disse teknologiene:

- **Raspberry Pi:** Kjører systemet.
- **Debian Linux:** Operativsystem på Raspberry Pi.
- **Python:** Brukes til overvåkning og logikk.
- **Flask:** Kobler Python sammen med nettsiden.
- **MariaDB:** Lagrer informasjon om registrerte enheter.
- **HTML:** Lager strukturen på nettsiden.
- **CSS:** Bestemmer utseendet på nettsiden.
- **Git og GitHub:** Brukes til versjonskontroll og lagring av prosjektet.
- **Trello:** Brukes til å planlegge og organisere arbeidsoppgaver.

## 3. Dette er utviklet

Følgende deler av prosjektet er gjennomført:

### Raspberry Pi og Linux
- Raspberry Pi er satt opp med Debian Linux.
- Prosjektet er lagret på Raspberry Pi.
- Python virtuelt miljø (`venv`) er opprettet.

### Database
- MariaDB er installert og startet.
- Databasen `network_monitoring` er opprettet.
- Tabellen `devices` er opprettet.
- Tabellen inneholder ID, enhetsnavn og IP-adresse.
- En egen databasebruker (`monitor_user`) er opprettet med begrensede rettigheter.

### Python og nettverksovervåkning
- Python kobler seg til MariaDB.
- Systemet henter registrerte enheter fra databasen.
- Ping brukes til å kontrollere om enhetene svarer.
- Systemet registrerer resultatene som `Online` eller `No Response`.
- Systemet teller antall registrerte enheter, enheter som er online og enheter som ikke svarer.

### Flask og nettside
- En Flask-applikasjon er opprettet.
- Flask henter informasjon fra MariaDB.
- Dashboardet viser totalt antall enheter, antall online og antall som ikke svarer.
- HTML og CSS brukes til å vise informasjonen på nettsiden.

### Testing og versjonskontroll
- Databaseforbindelsen er testet.
- Ping-funksjonen er testet.
- Prosjektet er lagret på GitHub.
- Git brukes til å lagre endringer med commits.

## 4. Gjenstående arbeid

Disse funksjonene skal utvikles videre:

1. **Vise status for hver enhet:** Vise `Online` eller `No Response` ved siden av hver PC i tabellen på nettsiden.
2. **Registrere enheter fra nettsiden:** Lage et skjema der administratoren kan skrive inn enhetsnavn og IP-adresse. Flask skal sende informasjonen til MariaDB.
3. **Slette enheter fra nettsiden:** Lage en sletteknapp slik at administratoren kan fjerne en registrert enhet uten å åpne MariaDB.

## 5. Hvordan systemet fungerer

1. Administratoren registrerer enheter med navn og IP-adresse i MariaDB.
2. Flask henter informasjonen fra databasen.
3. Python bruker ping for å kontrollere IP-adressene.
4. Python teller resultatene.
5. Flask sender informasjonen til HTML.
6. Dashboardet viser resultatene i nettleseren.

## 6. Begrensninger

- Systemet kontrollerer bare registrerte IP-adresser.
- Ping viser om en enhet svarer på ping, men `No Response` betyr ikke alltid at enheten er offline.
- Automatisk oppdagelse av enheter i nettverket er ikke utviklet.

## 7. Status for prosjektet

Prosjektet har en fungerende databaseforbindelse, ping-funksjon og et Flask-dashboard med oversikt over registrerte enheter og statusoversikt.

Det gjenstår å vise status for hver enkelt enhet og utvikle funksjoner for registrering og sletting direkte fra nettsiden.
