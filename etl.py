import csv
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "datos.csv"
OUT_PATH = BASE_DIR / "resumen.json"

filas_validas = []
with CSV_PATH.open(newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row.get("ok") == "1" and row.get("latencia_ms"):
            try:
                filas_validas.append(int(row["latencia_ms"]))
            except ValueError:
                continue

media = round(sum(filas_validas) / len(filas_validas), 1) if filas_validas else 0
resumen = {
    "filas_validas": len(filas_validas),
    "latencia_media_ms": media,
}

OUT_PATH.write_text(json.dumps(resumen, indent=2) + "\n", encoding="utf-8")
print(f"Filas válidas: {resumen['filas_validas']} | Latencia media: {resumen['latencia_media_ms']} ms")
