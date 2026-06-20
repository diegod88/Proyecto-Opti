import random
import json
import os

random.seed(42)

rangos = {
    "Pequena": {"P": (3, 10),  "CD": (6, 12),  "ZD": (8, 15)},
    "Mediana": {"P": (11, 20), "CD": (12, 24), "ZD": (16, 30)},
    "Grande":  {"P": (21, 35), "CD": (25, 40), "ZD": (31, 45)},
}

os.makedirs("instancias", exist_ok=True)


def generar_instancia(nombre, rango_p, rango_cd, rango_zd):

    # Tamaño de la red 
    p  = random.randint(*rango_p)
    cd = random.randint(*rango_cd)
    zd = random.randint(*rango_zd)

    # Demandas de las zonas
    demandas      = [random.randint(50, 150) for _ in range(zd)]
    demanda_total = sum(demandas)

    # Capacidades de plantas
    capacidad_base_planta = int(demanda_total * 1.2 / p) 
    capacidades_plantas   = [random.randint(capacidad_base_planta, capacidad_base_planta + 50) for _ in range(p)]

    # Validacion capacidades_plantas total > demanda_total
    if sum(capacidades_plantas) <= demanda_total:
        raise ValueError(f"{nombre}: capacidad total de plantas ({sum(capacidades_plantas)}) "
                         f"no supera la demanda total ({demanda_total}).")

    # nummero maximo de centros operativos: 
    centros_max = random.randint(1, cd - 1)

    # capacidades de CDs
    capacidad_base_cd = int(demanda_total * 1.1 / centros_max)
    capacidades_cd    = [random.randint(capacidad_base_cd, capacidad_base_cd + 100) for _ in range(cd)]

    # validacion de centros necesarios
    if not (1 <= centros_max < cd): 
        raise ValueError(f"{nombre}: centros_max={centros_max} debe cumplir 1 <= centros_max < CD={cd}.")

    # validacion de mayor capacidad cubren la demanda total
    capacidad_top_cds = sum(sorted(capacidades_cd, reverse=True)[:centros_max])
    if capacidad_top_cds < demanda_total:
        raise ValueError(f"{nombre}: los {centros_max} CDs más grandes (cap={capacidad_top_cds}) "
                         f"no cubren la demanda total ({demanda_total}).")

    # Costos de transporte
    costos_p_cd   = [[random.randint(2, 10) for _ in range(cd)] for _ in range(p)]
    costos_cd_zd  = [[random.randint(2,  8) for _ in range(zd)] for _ in range(cd)]

    # Costos fijos de CDs
    costo_fijo_piso  = int(demanda_total * 1.5 / cd)

    costo_fijo_techo = int(demanda_total * 4.0 / cd)
    costos_fijos_cd  = [random.randint(costo_fijo_piso, costo_fijo_techo) for _ in range(cd)]

    return {
        "P":                       p,
        "CD":                      cd,
        "ZD":                      zd,
        "centros_max":             centros_max,
        "demandas":                demandas,
        "capacidades_plantas":     capacidades_plantas,
        "capacidades_cd":          capacidades_cd,
        "costos_transporte_p_cd":  costos_p_cd,
        "costos_transporte_cd_zd": costos_cd_zd,
        "costos_fijos_cd":         costos_fijos_cd,
    }


for tipo, r in rangos.items():
    for i in range(1, 6):
        nombre = f"{tipo}_{i}"

        datos = generar_instancia(nombre, r["P"], r["CD"], r["ZD"])

        with open(os.path.join("instancias", f"{nombre}.json"), "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)

        print(f"{nombre:12s} | P={datos['P']:2d}  CD={datos['CD']:2d}  ZD={datos['ZD']:2d} "
              f"| centros_max={datos['centros_max']:2d}  demanda_total={sum(datos['demandas']):5d}")

print("\n15 instancias generadas")
