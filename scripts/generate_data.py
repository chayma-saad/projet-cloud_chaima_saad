"""Génère data/iris_demo.csv : données synthétiques, reproductibles (graine fixe)."""
import csv
import random
from pathlib import Path

random.seed(42)
# moyennes approximatives par espèce
MEANS = {"setosa": (5.0, 3.4, 1.5, 0.25), "versicolor": (5.9, 2.8, 4.3, 1.3), "virginica": (6.6, 3.0, 5.5, 2.0)}
OUTPUT = Path(__file__).parent.parent / "data" / "iris_demo.csv"

with OUTPUT.open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["species", "sepal_length", "sepal_width", "petal_length", "petal_width"])
    for species, means in MEANS.items():
        for _ in range(20):
            writer.writerow([species] + [round(random.gauss(m, m * 0.08), 1) for m in means])
