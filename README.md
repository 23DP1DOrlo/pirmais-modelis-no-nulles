# Pirmais modelis no nulles

Pēc 11 baltvīna mērījumiem mēģināju paredzēt, vai degustācijā vīns saņems vismaz 6 punktus no 10. [Rezultāti un kļūdas piemērs](rezultati.md)

## Ja Docker vēl nav instalēts

1. Lejupielādējiet Docker Desktop savai sistēmai un sekojiet instalēšanas norādēm ([Windows](https://docs.docker.com/desktop/setup/install/windows-install/), [macOS](https://docs.docker.com/desktop/setup/install/mac-install/) vai [Linux](https://docs.docker.com/desktop/setup/install/linux/)).
2. Atveriet Docker Desktop un pagaidiet, līdz tas sāk darboties.
3. Terminālī ievadiet `docker version`. Ja redzat versijas numuru gan pie `Client`, gan pie `Server`, viss ir gatavs.

## Kā palaist ar Docker

Kad Docker darbojas, atveriet termināli mapē, kur atrodas `Dockerfile`, un izpildiet abas komandas. Pirmajā reizē vajadzīgs internets, lai Docker lejupielādētu Python un bibliotēkas.

```sh
docker build -t pirmais-modelis .
docker run --rm pirmais-modelis
```

Programma izveidos `tirs.csv`, apmācīs modeli un parādīs rezultātus terminālī. Lai palaistu vēlreiz, pietiek ar otro komandu.

## Ar Python 3.13 bez Docker

Instalējiet [Python 3.13](https://www.python.org/downloads/windows/). Atveriet PowerShell projekta mapē, kur atrodas `requirements.txt`, un izpildiet komandas secīgi:

```powershell
py -3.13 --version
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe 01_tirisana.py
.\.venv\Scripts\python.exe 02_modelis.py
```

Ja pirmā komanda rāda `No suitable Python runtime found`, instalējiet Python 3.13, atveriet jaunu PowerShell logu un atkārtojiet pārbaudi.

Ja izmantojat VS Code pogu **Run**, atveriet **Python: Select Interpreter** un izvēlieties `.venv\Scripts\python.exe`.
