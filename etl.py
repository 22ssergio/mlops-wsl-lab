import csv

filas_validas = []
with open("datos.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["ok"] == "1" and row["latencia_ms"]:
            filas_validas.append(int(row["latencia_ms"]))

media = sum(filas_validas) / len(filas_validas) if filas_validas else 0
print(f"Filas válidas: {len(filas_validas)} | Latencia media: {media:.1f} ms")
import csv
import json
from pathlib import Path

filas_validas = []
with open("datos.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["ok"] == "1" and row["latencia_ms"]:
            try:
                filas_validas.append(int(row["latencia_ms"]))
            except ValueError:
                continue

media = round(sum(filas_validas) / len(filas_validas), 1) if filas_validas else 0
resumen = {
    "filas_validas": len(filas_validas),
    "latencia_media_ms": media,
}

Path("resumen.json").write_text(json.dumps(resumen, indent=2), encoding="utf-8")
print(f"Filas válidas: {resumen['filas_validas']} | Latencia media: {resumen['latencia_media_ms']} ms")
