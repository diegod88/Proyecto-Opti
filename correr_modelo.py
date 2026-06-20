import subprocess
import os
import csv
import time
import re

archivos = os.listdir("instancias_dzn")

with open("resultados/resultados.csv", "w", newline="", encoding="utf-8-sig") as archivo_csv:

    escritor = csv.writer(archivo_csv)

    escritor.writerow([
        "Instancia",
        "Estado",
        "Costo",
        "Centros_abiertos",
        "Tiempo_segundos",
        "Salida"
    ])

    for archivo in archivos:

        if archivo.endswith(".dzn"):

            print(f"Resolviendo {archivo}")

            inicio = time.time()

            resultado = subprocess.run(
                [
                    "C:/Program Files/MiniZinc/minizinc.exe",
                    "--solver",
                    "org.minizinc.mip.highs",
                    "--time-limit",
                    "60000",
                    "modelo.mzn",
                    os.path.join("instancias_dzn", archivo)
                ],
                capture_output=True,
                text=True
            )

            tiempo = round(time.time() - inicio, 2)

            salida = resultado.stdout + resultado.stderr

            if resultado.returncode == 0:
                estado = "OK"
            else:
                estado = "ERROR"

            costo = ""
            centros = ""

            match_costo = re.search(
                r"COSTO TOTAL \(Z\)\s*:\s*(\d+\.?\d*)",
                salida
            )

            if match_costo:
                costo = match_costo.group(1)

            match_centros = re.search(
                r"Centros habilitados\s*:\s*(.*)",
                salida
            )

            if match_centros:
                centros = match_centros.group(1)

            escritor.writerow([
                archivo,
                estado,
                costo,
                centros,
                tiempo,
                salida.replace("\n", " ")
            ])

print("Resultados guardados en resultados/resultados.csv")