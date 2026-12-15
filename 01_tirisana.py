from pathlib import Path

import pandas as pd


PROJECT = Path(__file__).resolve().parent
SOURCE = PROJECT / "dati" / "winequality-white.csv"
OUTPUT = PROJECT / "tirs.csv"


def main():
    # UCI failā kolonnas atdala semikols, tāpēc norādu šo atdalītāju, lai nolasītu visus 12 laukus.
    raw = pd.read_csv(SOURCE, sep=";")

    # Rindas ar tukšiem laukiem izslēdzu pirms pārējām pārbaudēm, jo modelim vajag pilnus ierakstus.
    complete = raw.dropna()

    # Visi 12 lauki ir skaitliski, tāpēc nederīgu tekstu pārvēršu par trūkstošu vērtību un šīs rindas izslēdzu.
    numeric = complete.apply(pd.to_numeric, errors="coerce").dropna()

    # Atstāju tikai veselus degustācijas vērtējumus skalā no 0 līdz 10, kas definēta datu avotā.
    score = numeric["quality"]
    valid = numeric[score.between(0, 10) & (score % 1 == 0)]

    # No pilniem dublikātiem (piemēram, 5. un 6. rindas) atstāju pirmo, lai kopijas nenonāktu gan treniņā, gan testā.
    clean = valid.drop_duplicates().copy()

    # Saglabāju CSV rindas numuru, skaitot galveni kā 1. rindu, lai varētu atrast kļūdaini prognozēto ierakstu.
    clean.insert(0, "avota_rinda", clean.index + 2)

    # Sakārtotos datus rakstu atsevišķā komatatdalītā failā, lai UCI oriģināls paliktu neskarts.
    clean.to_csv(OUTPUT, index=False)

    print(f"Rindas sākumā: {len(raw)}")
    print(f"  Izmestas trūkstošu vērtību dēļ: {len(raw) - len(complete)}")
    print(f"  Izmestas neskaitliska satura dēļ: {len(complete) - len(numeric)}")
    print(f"  Izmestas nederīga vērtējuma dēļ: {len(numeric) - len(valid)}")
    print(f"  Izmestas kā pilni dublikāti: {len(valid) - len(clean)}")
    print(f"Rindas beigās: {len(clean)} (saglabāts {OUTPUT.name})")


if __name__ == "__main__":
    main()
