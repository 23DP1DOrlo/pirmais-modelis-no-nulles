from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split


DATA = Path(__file__).resolve().with_name("tirs.csv")
SEED = 42
QUALITY_THRESHOLD = 6


def main():
    data = pd.read_csv(DATA)
    # Vērtējums dod pareizo atbildi, bet rindas numurs tikai norāda ieraksta vietu failā.
    target = data["quality"] >= QUALITY_THRESHOLD
    features = data.drop(columns=["avota_rinda", "quality"])

    # Testam atvēlu 20% rindu un abās daļās saglabāju līdzīgu klašu īpatsvaru.
    train_x, test_x, train_y, test_y = train_test_split(
        features, target, test_size=0.2, stratify=target, random_state=SEED
    )

    # Katrs no 200 kokiem lēmuma gala mezglā izmanto vismaz trīs treniņa paraugus.
    model = RandomForestClassifier(
        n_estimators=200, min_samples_leaf=3, random_state=SEED
    )
    model.fit(train_x, train_y)
    predictions = pd.Series(model.predict(test_x), index=test_x.index)

    # Bāzes līnija vienmēr izmanto to klasi, kas treniņa datos sastopama visbiežāk.
    majority_class = train_y.mode().iloc[0]
    baseline_correct = (test_y == majority_class).sum()
    baseline = baseline_correct / len(test_y)
    model_correct = (test_y == predictions).sum()
    accuracy = accuracy_score(test_y, predictions)

    print(f"Treniņš: {len(train_y)} (≥6: {train_y.sum()}), tests: {len(test_y)} (≥6: {test_y.sum()})")
    print(f"Modeļa precizitāte: {accuracy:.2%} | Bāzes līnija: {baseline:.2%}")
    print(f"Pareizās atbildes: modelim {model_correct}/{len(test_y)}, bāzes līnijai {baseline_correct}/{len(test_y)}")
    print(f"Starpība: {(accuracy - baseline) * 100:+.2f} procentpunkti")
    print(f"Bāzes līnijas klase: {'≥6' if majority_class else '<6'}")
    matrix = confusion_matrix(test_y, predictions, labels=[False, True])
    print("Kļūdu matrica (rindās īstā klase, kolonnās prognoze, secība <6, ≥6):")
    print(matrix)

    # Jo vairāk krītas testa precizitāte, sajaucot kolonnas vērtības, jo vairāk modelis uz tām paļaujas.
    importance = permutation_importance(
        model, test_x, test_y, scoring="accuracy", n_repeats=12, random_state=SEED
    )
    top_two = pd.Series(importance.importances_mean, index=features.columns).nlargest(2)
    print("Divas svarīgākās kolonnas (vidējais precizitātes kritums):")
    for column, drop in top_two.items():
        print(f"  {column}: {drop * 100:.2f} procentpunkti")

    errors = test_y[test_y != predictions]
    if errors.empty:
        print("Testā kļūdainu prognožu nebija.")
        return

    # Parādu kļūdu ar mazāko avota rindas numuru, lai piemēru varētu pārbaudīt avota failā.
    error_index = errors.index.min()
    error_row = data.loc[error_index]
    error_features = test_x.loc[[error_index]]
    predicted_class = predictions.loc[error_index]
    positive_score = model.predict_proba(error_features)[0, 1]
    print(f"Kļūdas piemērs: avota CSV {int(error_row['avota_rinda'])}. rinda")
    print(f"  Īstais vērtējums: {int(error_row['quality'])}, prognoze: {'≥6' if predicted_class else '<6'}")
    print(f"  Modeļa prognozētā varbūtība klasei ≥6: {positive_score:.2%}")
    for column in top_two.index:
        lower = train_x.loc[~train_y, column].median()
        higher = train_x.loc[train_y, column].median()
        print(f"  {column}: {error_row[column]:g} (treniņa mediānas: <6 {lower:g}, ≥6 {higher:g})")


if __name__ == "__main__":
    main()
