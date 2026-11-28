"""
generar_datos_iniciales.py
--------------------------
Genera los dos insumos del proyecto a partir del dataset público "Wine"
(UCI Machine Learning Repository, Forina et al.), que viene incluido en
scikit-learn y por tanto no requiere conexión a internet:

  1. data/raw/wine_inicial.csv  -> mediciones químicas de cada muestra
                                   (dataset con origen CSV).
  2. database/02_inserts.sql    -> datos de las entidades `cultivar` y
                                   `muestra` (dataset con origen en la BD).

La etiqueta (cultivar) NO se guarda en el CSV: vive en la base de datos.
Así, para entrenar el modelo de IA es obligatorio unir ambas fuentes.

Uso:
    python scripts/generar_datos_iniciales.py
"""
from pathlib import Path

import pandas as pd
from sklearn.datasets import load_wine

RAIZ = Path(__file__).resolve().parents[1]
CSV_SALIDA = RAIZ / "data" / "raw" / "wine_inicial.csv"
SQL_SALIDA = RAIZ / "database" / "02_inserts.sql"

# Nombres de columnas en español (mismo orden que el dataset original)
COLUMNAS_ES = {
    "alcohol": "alcohol",
    "malic_acid": "acido_malico",
    "ash": "ceniza",
    "alcalinity_of_ash": "alcalinidad_ceniza",
    "magnesium": "magnesio",
    "total_phenols": "fenoles_totales",
    "flavanoids": "flavonoides",
    "nonflavanoid_phenols": "fenoles_no_flavonoides",
    "proanthocyanins": "proantocianinas",
    "color_intensity": "intensidad_color",
    "hue": "matiz",
    "od280/od315_of_diluted_wines": "od280_od315",
    "proline": "prolina",
}

# Entidad cultivar: las 3 clases del dataset corresponden a tres vinos
# tintos del Piamonte (Italia) según la documentación original (PARVUS).
CULTIVARES = [
    (1, "Barolo", "Nebbiolo", "Piamonte", "Italia", "Tinto", "Alto",
     "Vino estructurado y tánico, de larga guarda."),
    (2, "Grignolino", "Grignolino", "Piamonte", "Italia", "Tinto", "Ligero",
     "Vino de color pálido, aromático y de taninos marcados."),
    (3, "Barbera", "Barbera", "Piamonte", "Italia", "Tinto", "Medio",
     "Vino de acidez alta, color intenso y taninos suaves."),
]
PREFIJO = {1: "BRL", 2: "GRG", 3: "BRB"}


def sql_txt(valor: str) -> str:
    """Escapa comillas simples para SQL."""
    return "'" + str(valor).replace("'", "''") + "'"


def main() -> None:
    wine = load_wine(as_frame=True)
    df = wine.frame.rename(columns=COLUMNAS_ES)
    df.insert(0, "muestra_id", range(1, len(df) + 1))
    df["cultivar_id"] = df["target"] + 1          # clases 1, 2, 3
    df = df.drop(columns="target")

    # ---------- 1) CSV (sin la etiqueta) ----------
    CSV_SALIDA.parent.mkdir(parents=True, exist_ok=True)
    df.drop(columns="cultivar_id").to_csv(CSV_SALIDA, index=False)

    # ---------- 2) INSERTs para la base de datos ----------
    contador = {1: 0, 2: 0, 3: 0}
    lineas = [
        "-- =====================================================================",
        "--  Archivo : 02_inserts.sql",
        "--  Objetivo: Ingresar información en las entidades cultivar y muestra.",
        "--  Generado por scripts/generar_datos_iniciales.py",
        "-- =====================================================================",
        "",
        "PRAGMA foreign_keys = ON;",
        "BEGIN TRANSACTION;",
        "",
        "-- Entidad 1: cultivar (3 registros)",
        "INSERT INTO cultivar (cultivar_id, nombre, uva, region, pais, color, cuerpo, descripcion) VALUES",
    ]
    filas_c = [
        "    (" + ", ".join([str(c[0])] + [sql_txt(v) for v in c[1:]]) + ")"
        for c in CULTIVARES
    ]
    lineas.append(",\n".join(filas_c) + ";")
    lineas += ["", f"-- Entidad 2: muestra ({len(df)} registros)",
               "INSERT INTO muestra (muestra_id, codigo, cultivar_id) VALUES"]
    filas_m = []
    for _, fila in df.iterrows():
        cid = int(fila["cultivar_id"])
        contador[cid] += 1
        codigo = f"{PREFIJO[cid]}-{contador[cid]:03d}"
        filas_m.append(f"    ({int(fila['muestra_id'])}, {sql_txt(codigo)}, {cid})")
    lineas.append(",\n".join(filas_m) + ";")
    lineas += ["", "COMMIT;", ""]
    SQL_SALIDA.write_text("\n".join(lineas), encoding="utf-8")

    print(f"CSV generado : {CSV_SALIDA.relative_to(RAIZ)}  -> {df.shape[0]} filas")
    print(f"SQL generado : {SQL_SALIDA.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
