import pandas as pd
import matplotlib.pyplot as plt
import ast
import re


df = pd.read_csv("resultados/resultados.csv")


def obtener_tipo(nombre):
    if "Pequena" in nombre:
        return "Pequena"
    if "Mediana" in nombre:
        return "Mediana"
    return "Grande"


def extraer_tamanos(salida):
    p = int(re.search(r"P=(\d+)", salida).group(1))
    cd = int(re.search(r"CD=(\d+)", salida).group(1))
    zd = int(re.search(r"ZD=(\d+)", salida).group(1))

    return p, cd, zd


def contar_centros(x):
    try:
        return len(ast.literal_eval(x))
    except:
        return 0


df["Tipo"] = df["Instancia"].apply(obtener_tipo)


df[["P","CD","ZD"]] = df["Salida"].apply(
    lambda x: pd.Series(extraer_tamanos(x))
)


df["Centros_abiertos"] = df["Centros_abiertos"].apply(contar_centros)


df["Variables"] = (
    df["P"] * df["CD"]
    +
    df["CD"] * df["ZD"]
    +
    df["CD"]
)


df["Restricciones"] = (
    df["P"]
    +
    df["CD"]
    +
    df["ZD"]
    + 1
)


df.to_csv(
    "resultados/tabla_resumen.csv",
    index=False
)


# Grafico costos
plt.figure(figsize=(8,5))

plt.bar(
    df["Instancia"],
    df["Costo"]
)

plt.xticks(rotation=45)

plt.ylabel("Costo total")

plt.title(
    "Costo total por instancia"
)

plt.tight_layout()

plt.savefig(
    "resultados/grafico_costos.png"
)


# Centros abiertos

plt.figure(figsize=(8,5))

plt.bar(
    df["Instancia"],
    df["Centros_abiertos"]
)

plt.xticks(rotation=45)

plt.ylabel("Centros abiertos")

plt.title(
    "Centros de distribución habilitados"
)

plt.tight_layout()

plt.savefig(
    "resultados/grafico_centros.png"
)


# Tiempo
plt.figure(figsize=(8,5))

plt.bar(
    df["Instancia"],
    df["Tiempo_segundos"]
)

plt.xticks(rotation=45)

plt.ylabel("Segundos")

plt.title(
    "Tiempo de resolución"
)

plt.tight_layout()

plt.savefig(
    "resultados/grafico_tiempos.png"
)



# Complejidad
plt.figure(figsize=(8,5))

plt.scatter(
    df["Variables"],
    df["Tiempo_segundos"]
)

plt.xlabel(
    "Número de variables"
)

plt.ylabel(
    "Tiempo (segundos)"
)

plt.title(
    "Impacto de dimensionalidad en tiempo"
)

plt.tight_layout()

plt.savefig(
    "resultados/grafico_variables.png"
)


print("Análisis generado correctamente")