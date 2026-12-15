# Pirmais modelis no nulles

Projekts attīra UCI `Wine Quality` baltā Vinho Verde datus un apmāca klasifikatoru. No 11 laboratorijas mērījumiem tas prognozē, vai degustācijas vērtējums sasniedz vismaz 6 punktus no 10. Testā modeļa precizitāti salīdzina ar prognozi, kas vienmēr izvēlas treniņa datos biežāko klasi.

## Palaišana ar Docker

Projektu var palaist ar Docker Engine vai Docker Desktop. Izpildi abas komandas repozitorija mapē.

```sh
docker build -t pirmais-modelis .
docker run --rm pirmais-modelis
```

`docker build` izveido attēlu ar Python 3.13, bibliotēkām, datiem un abiem skriptiem. `docker run` no attēla izveido konteineru, vispirms palaiž tīrīšanu un pēc tās sekmīgas pabeigšanas palaiž modeli. Rezultāti parādās terminālī. Konteinera darba mapē izveidotais `tirs.csv` pazūd, kad `--rm` pēc izpildes izdzēš konteineru. Gatava CSV kopija ir pieejama repozitorijā.

Bibliotēkas attēlā tiek instalētas pirms koda kopēšanas, tāpēc pēc izmaiņām skriptos Docker var atkārtoti izmantot atkarību slāni. Abās palaišanas vidēs izmanto to pašu `requirements.txt`.

## Palaišana ar Python

Vajadzīgs Python 3.13. Tiešās atkarības ir `pandas` darbam ar CSV un `scikit-learn` modeļa apmācībai un novērtēšanai. Precīzas bibliotēku versijas, ieskaitot to atkarības, ir norādītas [requirements.txt](requirements.txt).

```sh
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python 01_tirisana.py
python 02_modelis.py
```

Komandas paredzētas macOS un Linux. Windows PowerShell vidē izmanto `py -3.13 -m venv .venv` un aktivizē vidi ar `.\.venv\Scripts\Activate.ps1`. Vietējā palaišanā `tirs.csv` tiek saglabāts repozitorija mapē.

## Faili

| Fails | Saturs |
| --- | --- |
| [dati/winequality-white.csv](dati/winequality-white.csv) | Oriģinālie UCI dati ar semikolu kā atdalītāju |
| [dati/AVOTS.txt](dati/AVOTS.txt) | Datu autori, avota saite, lejupielādes datums, licence un kontrolsumma |
| [01_tirisana.py](01_tirisana.py) | Pārbauda vērtības, izņem pilnus dublikātus un izvada rindu skaitu |
| [tirs.csv](tirs.csv) | Attīrītie dati ar norādi uz oriģinālā CSV rindu |
| [02_modelis.py](02_modelis.py) | Sadala datus, apmāca modeli un izvada testa rezultātus |
| [rezultati.md](rezultati.md) | Rezultātu analīze, kļūdas piemērs un pašvērtējums |
| [Dockerfile](Dockerfile) | Atkārtojama programmas palaišana konteinerā |

## Ko parādīt aizstāvēšanā

1. Parādi vienu pilnu dublikātu oriģinālajā CSV un paskaidro, kā pirmā skripta izdruka parāda izņemto rindu skaitu.
2. Parādi, kāpēc `quality` un `avota_rinda` ir izņemtas no modeļa ievades un kāpēc dublikātus izņem pirms datu dalīšanas.
3. Izskaidro, kāpēc bāzes līnijas klasi nosaka treniņa datos un kā abas precizitātes salīdzina uz vienām un tām pašām testa rindām.
4. Palaid darbu ar Docker, atver kļūdas piemēru oriģinālajā CSV un paskaidro, kā mērījumu sajaukšana palīdz novērtēt kolonnas svarīgumu.
