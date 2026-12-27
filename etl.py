import csv

filas_validas = []
with open("datos.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["ok"] == "1" and row["latencia_ms"]:
            filas_validas.append(int(row["latencia_ms"]))

media = sum(filas_validas) / len(filas_validas) if filas_validas else 0
print(f"Filas válidas: {len(filas_validas)} | Latencia media: {media:.1f} ms")
