# Rezultāti

Izvēlējos [UCI Wine Quality](dati/AVOTS.txt) datus par Vinho Verde baltvīnu no Portugāles ziemeļiem. Katrā rindā ir 11 mērījumi un degustācijas vērtējums no 0 līdz 10.

No 4 898 rindām izņēmu 937 dublikātus. Piemēram, 5. un 6. rinda pilnībā sakrita. Atstāju pirmo, lai viens un tas pats piemērs nevarētu nonākt gan treniņā, gan testā. Tukšu lauku, teksta skaitļu vietā un nederīgu vērtējumu nebija. Palika 3 961 rinda.

## Kā modelim veicās

Ar 3 168 rindām apmācīju `RandomForestClassifier`, bet 793 atstāju pārbaudei. Modelim pēc mērījumiem bija jāparedz, vai vīns saņems vismaz 6 punktus. Izvēlējos 6, jo tas ir pirmais veselais skaitlis virs skalas viduspunkta.

Treniņa datos visbiežāk sastopamā atbilde bija “vismaz 6”. Ja testā vienmēr atbildētu tā, pareizas būtu 523 no 793 atbildēm (65,95%). Tā ir mana bāzes līnija.

Docker vidē modelis pareizi atbildēja 603 reizes (76,04%). Ieguvums ir 10,09 procentpunkti jeb 80 papildu pareizas atbildes. Manuprāt, tā ir jūtama atšķirība, jo uz katriem desmit paraugiem sanāk apmēram viena pareiza atbilde vairāk. Palaižot ar Python uz macOS, rezultāts bija nedaudz zemāks (75,54%).

## Kas ietekmēja prognozi

Pēc kārtas sajaucu katras kolonnas vērtības testa datos un skatījos, cik ļoti kritās precizitāte. Visvairāk modelis paļāvās uz alkohola saturu (`alcohol`) un gaistošo skābumu (`volatile acidity`). Tas šķiet loģiski, jo treniņa datos augstāk novērtētajiem vīniem alkohola satura mediāna bija lielāka, bet gaistošā skābuma mediāna mazāka.

[Oriģinālā CSV](dati/winequality-white.csv#L3) 3. rindā vīns saņēma tieši 6 punktus, bet modelis prognozēja mazāk par 6.

```text
6.3;0.3;0.34;1.6;0.049;14;132;0.994;3.3;0.49;9.5;6
```

Šim vīnam alkohola saturs bija 9,5 un gaistošais skābums 0,30. Abi skaitļi ir tuvāki zemāk novērtēto vīnu mediānām (9,7 un 0,29) nekā pārējo vīnu mediānām (10,9 un 0,25). Iespējams, tāpēc modelis kļūdījās.

Ar šo modeli nedrīkst automātiski noraidīt vīna partijas pirms degustācijas. Docker vidē no 523 paraugiem, kas saņēma vismaz 6 punktus, modelis kļūdaini noraidītu 86.

## Pašvērtējums

Man izdevās atrast dublikātus un apmācīt modeli, kas pārspēja bāzes līniju. Visus vīnus ar 6 punktiem pareizi atpazīt neizdevās. Nākamreiz izmēģinātu vairākus datu sadalījumus, lai redzētu, cik ļoti rezultāts mainās.
