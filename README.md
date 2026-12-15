# Pirmais modelis no nulles

Pēc 11 baltvīna mērījumiem mēģināju paredzēt, vai degustācijā vīns saņems vismaz 6 punktus no 10. [Rezultāti un kļūdas piemērs](rezultati.md)

## Kā palaist ar Docker

Palaidiet [Docker Desktop](https://docs.docker.com/desktop/) un atveriet termināli mapē, kur atrodas `Dockerfile`. Pirmajā reizē vajadzīgs internets, lai Docker lejupielādētu Python un bibliotēkas.

```sh
docker build -t pirmais-modelis .
docker run --rm pirmais-modelis
```

Programma izveidos `tirs.csv`, apmācīs modeli un parādīs rezultātus terminālī. Lai palaistu vēlreiz, pietiek ar otro komandu.

## Ar Python 3.13 bez Docker

Izmantoju `pandas` datu tīrīšanai un `scikit-learn` modeļa apmācībai. Visas versijas ir failā [requirements.txt](requirements.txt).

```sh
python -m pip install -r requirements.txt
python 01_tirisana.py
python 02_modelis.py
```

Ja datorā Python palaiž ar `python3` vai `py`, lietojiet šo komandu `python` vietā.
