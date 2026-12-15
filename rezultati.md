# Rezultāti

## Dati

UCI datu kopas **Wine Quality** baltajā apakškopā ir 4 898 Portugāles ziemeļos ražotā Vinho Verde vīna ieraksti. Katrā rindā ir 11 fizikāli ķīmiski mērījumi un degustācijā piešķirtais vērtējums `quality` skalā no 0 līdz 10. Darbā izmantoju baltā vīna CSV. [UCI datu kopas apraksts](https://archive.ics.uci.edu/dataset/186/wine+quality) · [Avots un licence](dati/AVOTS.txt)

## Datu tīrīšana

| Pārbaude | Rindu skaits |
| --- | ---: |
| Sākumā | 4 898 |
| Izmestas trūkstošu vērtību dēļ | 0 |
| Izmestas neskaitliska satura dēļ | 0 |
| Izmestas nederīga degustācijas vērtējuma dēļ | 0 |
| Izmestas kā pilni dublikāti | 937 |
| Saglabātas failā `tirs.csv` | 3 961 |

Piemēram, oriģinālā CSV 5. un 6. rindā sakrīt visi 11 mērījumi un vērtējums 6. No katras identisko rindu grupas atstāju pirmo ierakstu. Citādi viena kopija varētu nonākt treniņā, otra testā, un modelis iegūtu priekšrocību, atpazīstot jau redzētu piemēru. Avotā trūkst paraugu identifikatoru, tāpēc iespējams, ka dažas izņemtās rindas aprakstīja atšķirīgus paraugus ar vienādiem mērījumiem. Pēc tīrīšanas palika 3 961 unikāla 11 mērījumu kombinācija.

Oriģināls izmanto semikolus, savukārt attīrītajā CSV lauki atdalīti ar komatiem. Pievienotā kolonna `avota_rinda` norāda uz oriģinālā faila rindu, skaitot galveni kā 1. rindu.

## Modelis un bāzes līnija

Modelis prognozē, vai paraugs degustācijā saņems **vismaz 6 punktus**. Izvēlējos 6 kā pirmo veselo vērtējumu virs skalas viduspunkta 5. Tādējādi 5 un 6 punkti pieder dažādām klasēm, bet 6 un 9 punkti pieder vienai klasei. Modeļa ievadē ir tikai 11 mērījumi. Kolonna `quality` nosaka pareizo atbildi, bet `avota_rinda` palīdz atrast ierakstu oriģinālajā failā.

Ar fiksētu nejaušības iestatījumu (`random_state=42`) dati sadalīti 3 168 treniņa un 793 testa rindās. Stratificēšana uztur līdzīgu klašu īpatsvaru abās daļās. Nejaušais mežs (`RandomForestClassifier`) apvieno 200 lēmumu koku prognozes. Bāzes līnija katrai testa rindai prognozē **vismaz 6**, jo šī klase treniņā parādās 2 090 no 3 168 reizēm. Precizitāte (`accuracy`) ir pareizo atbilžu daļa no 793 testa rindām.

| Palaišanas vide | Modeļa precizitāte | Bāzes līnijas precizitāte | Starpība |
| --- | ---: | ---: | ---: |
| Docker (Linux ARM64) | 76,04% (603/793) | 65,95% (523/793) | +10,09 procentpunkti |
| Python 3.13 (macOS ARM64) | 75,54% (599/793) | 65,95% (523/793) | +9,58 procentpunkti |

Docker vidē modelis pareizi atpazina 166 paraugus ar vērtējumu zem 6, kurus bāzes līnija būtu novērtējusi par augstu. Vienlaikus tas kļūdaini pazemināja 86 paraugu klasi. Kopējais ieguvums ir **80 papildu pareizas atbildes** jeb aptuveni viena uz katriem desmit testa paraugiem. Uzskatu to par būtisku praktisku uzlabojumu šajā izlasē. Abās vidēs modelis pārspēja bāzes līniju, lai gan pareizo atbilžu skaits atšķīrās par četrām. Rezultāts raksturo vienu treniņa un testa sadalījumu.

### Kļūdu matrica Docker vidē

| Īstā klase | Prognoze zem 6 | Prognoze vismaz 6 |
| --- | ---: | ---: |
| Zem 6 | 166 | 104 |
| Vismaz 6 | 86 | 437 |

## Divas svarīgākās kolonnas

Katras kolonnas vērtības testa datos sajaucu 12 reizes un izmērīju vidējo precizitātes kritumu. Pārējo kolonnu vērtības un īstās atbildes palika savās testa rindās. [scikit-learn dokumentācija par permutāciju svarīgumu](https://scikit-learn.org/1.6/modules/generated/sklearn.inspection.permutation_importance.html)

| Kolonna | Vidējais precizitātes kritums Docker palaišanā |
| --- | ---: |
| `alcohol` (alkohola saturs) | 5,78 procentpunkti |
| `volatile acidity` (gaistošais skābums) | 4,14 procentpunkti |

Rezultāts ir loģisks šiem datiem. Treniņa rindās klasei **vismaz 6** alkohola satura mediāna bija 10,9, savukārt klasei **zem 6** tā bija 9,7. Gaistošā skābuma mediānas bija attiecīgi 0,25 un 0,29. Tātad šie mērījumi palīdz modelim atšķirt klases. Permutāciju svarīgums rāda, cik daudz modelis izmanto mērījumu, un pats par sevi nevar noteikt cēloņsakarību.

## Konkrēta kļūdaina prognoze

Oriģinālā CSV **3. rindā**, skaitot galveni kā 1. rindu, īstais vērtējums ir **6**, bet modelis prognozēja klasi **zem 6**. Docker palaišanā modeļa aprēķinātā varbūtība klasei **vismaz 6** šim ierakstam bija 23,17%.

Pilns ieraksts no [oriģinālā CSV](dati/winequality-white.csv#L3) ar avota kolonnu nosaukumiem

```text
"fixed acidity";"volatile acidity";"citric acid";"residual sugar";"chlorides";"free sulfur dioxide";"total sulfur dioxide";"density";"pH";"sulphates";"alcohol";"quality"
6.3;0.3;0.34;1.6;0.049;14;132;0.994;3.3;0.49;9.5;6
```

Šajā rindā alkohola saturs ir 9,5 un gaistošais skābums ir 0,30. Abi skaitļi ir tuvāki klases **zem 6** mediānām (9,7 un 0,29) nekā klases **vismaz 6** mediānām (10,9 un 0,25). Tas ir ticams kļūdas skaidrojums, jo abas kolonnas bija modelim vissvarīgākās. Konkrētajā prognozē koki izmantoja arī citus mērījumus, tāpēc salīdzinājums ar mediānām dod iespējamu skaidrojumu.

## Lietojuma ierobežojums

Ar šo modeli nedrīkst automātiski noraidīt jauna ražotāja vīna partiju degustācijas atlasē. Tas pārbaudīts tikai uz vienas baltā Vinho Verde datu kopas, un pat tajā Docker palaišanā 86 no 523 paraugiem ar īsto vērtējumu vismaz 6 tika ielikti zemākajā klasē. Šādā atlasē tas varētu noraidīt partiju, kas degustācijā sasniegtu vajadzīgo slieksni.

## Pašvērtējums

Izdevās iztīrīt dublikātus un apmācīt modeli, kas testā pārspēja biežākās klases prognozi. Neizdevās droši atšķirt visus paraugus pie 6 punktu sliekšņa, kā parāda kļūda oriģinālā CSV 3. rindā. Nākamreiz pārbaudītu modeli ar vairākiem datu sadalījumiem un salīdzinātu, cik bieži tas kļūdās katrā klasē.
