# Pirmais modelis no nulles

Vai pēc 11 laboratorijas mērījumiem var paredzēt, ka baltais Vinho Verde vīns degustācijā saņems vismaz 6 punktus no 10? Programma attīra [UCI datus](dati/AVOTS.txt), apmāca modeli un pārbauda tā prognozes ar 793 piemēriem, kurus modelis apmācības laikā nav redzējis.

**Lai apskatītu secinājumus, atveriet [rezultati.md](rezultati.md).** Lai atkārtotu eksperimentu, izpildiet tālāk norādītās darbības.

## Palaišana ar Docker

Docker sagatavo atsevišķu vidi ar Python 3.13, vajadzīgajām bibliotēkām, datiem un abiem skriptiem. Tādējādi pārbaudei pietiek ar Docker. Python un bibliotēkas datorā atsevišķi nav jāinstalē. Pirmajai būvēšanai vajadzīgs interneta savienojums.

### 1. Sagatavojiet Docker

Ja Docker jau darbojas, pārejiet pie 2. soļa. Citādi atveriet [Docker Desktop instalēšanas instrukciju](https://docs.docker.com/desktop/), izvēlieties savu operētājsistēmu un instalējiet programmu. Atveriet **Docker Desktop** un sagaidiet, līdz Docker dzinējs ir gatavs darbam. Windows vidē izmantojiet Linux konteinerus.

### 2. Atveriet projekta mapi terminālī

GitHub projekta lapā izvēlieties **Code → Download ZIP** un izpakojiet lejupielādēto failu. Ja projekts jau ir datorā, izmantojiet esošo mapi. Atveriet mapi, kurā blakus atrodas `Dockerfile`, `README.md` un `dati`.

- **Windows** — File Explorer adreses joslā ierakstiet `powershell` un nospiediet Enter.
- **macOS** — atveriet Terminal, ierakstiet `cd` un atstarpi, ievelciet projekta mapi termināļa logā un nospiediet Enter.
- **Linux** — failu pārvaldniekā atveriet projekta mapi un izvēlieties **Open in Terminal**.

Ievadiet šo komandu un nospiediet Enter.

```sh
docker version
```

Ja redzamas sadaļas **Client** un **Server** ar versiju numuriem, Docker ir gatavs.

### 3. Izveidojiet Docker attēlu

```sh
docker build -t pirmais-modelis .
```

Nokopējiet arī **punktu komandas beigās**. Tas norāda pašreizējo mapi. Docker izlasa [Dockerfile](Dockerfile) un sagatavo programmas palaišanai vajadzīgo failu kopumu jeb attēlu ar nosaukumu `pirmais-modelis`. Pirmajā reizē lejupielāde var aizņemt vairākas minūtes. Pagaidiet, līdz komanda beidzas bez kļūdām.

### 4. Palaidiet eksperimentu

```sh
docker run --rm pirmais-modelis
```

Docker no attēla izveido pagaidu vidi jeb konteineru. [01_tirisana.py](01_tirisana.py) nolasa [oriģinālo CSV](dati/winequality-white.csv) un izveido jaunu `tirs.csv`. Tikai pēc veiksmīgas tīrīšanas [02_modelis.py](02_modelis.py) nolasa šo failu, apmāca modeli un izvada rezultātus tajā pašā terminālī.

**Pārbaude ir pabeigta**, kad redzat kļūdainās prognozes piemēru un atkal varat ievadīt komandas. Zemāk redzams termināļa izvades fragments no pārbaudes Docker vidē (Linux ARM64).

```text
Rindas sākumā: 4898
  Izmestas kā pilni dublikāti: 937
Rindas beigās: 3961 (saglabāts tirs.csv)
Treniņš: 3168 (≥6: 2090), tests: 793 (≥6: 523)
Modeļa precizitāte: 76.04% | Bāzes līnija: 65.95%
Pareizās atbildes: modelim 603/793, bāzes līnijai 523/793
Starpība: +10.09 procentpunkti
```

Bāzes līnija vienmēr atbild “vismaz 6”, jo tā ir biežākā atbilde treniņa datos. Modelis testā pareizi atbildēja par 80 reizēm vairāk. Citā vidē precizitāte var nedaudz atšķirties. Pilns salīdzinājums un kļūdas skaidrojums ir [rezultātu aprakstā](rezultati.md).

`--rm` pēc izpildes izdzēš pagaidu konteineru un tajā izveidoto failu. Izvade paliek terminālī, bet [tirs.csv](tirs.csv) kopija ir pieejama projekta mapē. Atkārtotai pārbaudei pietiek ar 4. soli. Ja mainīti skripti, dati vai bibliotēkas, vispirms atkārtojiet 3. soli.

**Papildu pārbaude bez tīkla.** Kad attēls ir izveidots, varat atkārtot eksperimentu ar izslēgtu konteinera tīkla piekļuvi. Visi dati un bibliotēkas jau ir attēlā.

```sh
docker run --rm --network none pirmais-modelis
```

## Ja palaišana neizdodas

| Ko redzat | Kā rīkoties |
| --- | --- |
| `docker: command not found` vai `docker is not recognized` | Pārbaudiet, vai Docker ir instalēts. Pēc instalēšanas aizveriet un no jauna atveriet termināli. |
| `Cannot connect` vai trūkst sadaļas `Server` | Palaidiet Docker Desktop, sagaidiet dzinēja startu un vēlreiz izpildiet `docker version`. |
| `Dockerfile: no such file or directory` | Izpildiet `ls`. Ja sarakstā trūkst `Dockerfile`, atveriet pareizo mapi un pārbaudiet punktu būvēšanas komandas beigās. |
| `Unable to find image` | Pārbaudiet, vai 3. solis beidzās sekmīgi un abās komandās sakrīt nosaukums `pirmais-modelis`. |
| Lejupielādes laikā parādās `timeout` | Pārbaudiet interneta savienojumu un atkārtojiet būvēšanu. |

## Alternatīva ar Python 3.13

Ja izmantojat Docker, šo sadaļu var izlaist. Vietējai palaišanai vajadzīga bibliotēka `pandas` darbam ar CSV un `scikit-learn` modeļa apmācībai un novērtēšanai. Versijas un papildu atkarības ir norādītas [requirements.txt](requirements.txt). Izpildiet komandas projekta mapē pēc kārtas. Tās izveidos atsevišķu Python vidi un saglabās `tirs.csv` projekta mapē.

**macOS un Linux**

```sh
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python 01_tirisana.py
.venv/bin/python 02_modelis.py
```

**Windows PowerShell**

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe 01_tirisana.py
.\.venv\Scripts\python.exe 02_modelis.py
```
