import csv
import math
import re
from pathlib import Path


def clean_csv(source: Path, destination: Path) -> tuple[int, int]:
    """Écrit le CSV nettoyé et renvoie les nombres de lignes et doublons."""
    with source.open(encoding="utf-8-sig", newline="") as input_file:
        reader = csv.reader(input_file)
        raw_columns = next(reader, [])
        columns = [
            re.sub(r"[^a-z0-9]+", "_", name.strip().lower()).strip("_")
            for name in raw_columns
        ]
        if "" in columns or len(columns) != len(set(columns)) or "bankrupt" not in columns:
            raise ValueError("Le CSV doit avoir des noms uniques et une colonne Bankrupt?.")
        target_index = columns.index("bankrupt")
        seen = set()
        rows = []
        duplicates = 0
        for values in reader:
            if not values:
                continue
            if len(values) != len(columns):
                raise ValueError(f"Nombre de champs inattendu à la ligne {reader.line_num}.")
            values = [value.strip() for value in values]
            if values[target_index] not in {"0", "1"}:
                raise ValueError(f"Cible invalide à la ligne {reader.line_num}.")
            for value in values:
                if value and not math.isfinite(float(value)):
                    raise ValueError(f"Valeur non finie à la ligne {reader.line_num}.")
            row = tuple(values)
            if row in seen:
                duplicates += 1
                continue
            seen.add(row)
            rows.append(row)

    if not rows:
        raise ValueError("Le CSV ne contient aucune observation.")
    with destination.open("w", encoding="utf-8", newline="") as output_file:
        writer = csv.writer(output_file)
        writer.writerow(columns)
        writer.writerows(rows)
    return len(rows), duplicates
