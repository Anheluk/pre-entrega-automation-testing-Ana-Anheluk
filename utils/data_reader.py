import csv
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

def leer_csv(nombre):
    with open(DATA_DIR / nombre, newline="", encoding="utf-8") as f:
        return [tuple(fila.values()) for fila in csv.DictReader(f)]

def leer_json(nombre):
    with open(DATA_DIR / nombre, encoding="utf-8") as f:
        return json.load(f)