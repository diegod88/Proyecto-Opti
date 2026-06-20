import json
import os

CARPETA_JSON = "instancias"
CARPETA_DZN = "instancias_dzn"

os.makedirs(CARPETA_DZN, exist_ok=True)


def escribir_matriz(f, nombre, matriz):
    filas = len(matriz)
    columnas = len(matriz[0])

    f.write(f"{nombre} = array2d(1..{filas}, 1..{columnas}, [\n")

    valores = []

    for fila in matriz:
        valores.extend(fila)

    f.write(", ".join(map(str, valores)))

    f.write("\n]);\n\n")


for archivo in os.listdir(CARPETA_JSON):

    if not archivo.endswith(".json"):
        continue

    ruta_json = os.path.join(CARPETA_JSON, archivo)

    with open(ruta_json, "r", encoding="utf-8") as f:
        datos = json.load(f)

    nombre_salida = archivo.replace(".json", ".dzn")
    ruta_dzn = os.path.join(CARPETA_DZN, nombre_salida)

    with open(ruta_dzn, "w", encoding="utf-8") as f:

        f.write(f"P = {datos['P']};\n")
        f.write(f"CD = {datos['CD']};\n")
        f.write(f"ZD = {datos['ZD']};\n")
        f.write(f"centros_max = {datos['centros_max']};\n\n")

        f.write(
            "demandas = [" +
            ", ".join(map(str, datos["demandas"])) +
            "];\n\n"
        )

        f.write(
            "capacidades_plantas = [" +
            ", ".join(map(str, datos["capacidades_plantas"])) +
            "];\n\n"
        )

        f.write(
            "capacidades_cd = [" +
            ", ".join(map(str, datos["capacidades_cd"])) +
            "];\n\n"
        )

        f.write(
            "costos_fijos_cd = [" +
            ", ".join(map(str, datos["costos_fijos_cd"])) +
            "];\n\n"
        )

        escribir_matriz(
            f,
            "costos_transporte_p_cd",
            datos["costos_transporte_p_cd"]
        )

        escribir_matriz(
            f,
            "costos_transporte_cd_zd",
            datos["costos_transporte_cd_zd"]
        )

    print(f"[OK] {nombre_salida}")

print("Conversión terminada.")