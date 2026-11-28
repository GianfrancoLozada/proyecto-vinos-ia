# 🍷 Clasificación de vinos con Inteligencia Artificial

Trabajo académico final – **Herramientas para Inteligencia Artificial**.
Aplicación de IA construida con librerías de software libre que identifica el cultivar de un vino (Barolo, Grignolino o Barbera) a partir de su análisis químico.

📄 **Informe completo:** [Wiki del proyecto](https://github.com/GianfrancoLozada/proyecto-vinos-ia/wiki)

| Notebook | Abrir |
|---|---|
| `01_crear_base_datos.ipynb` – crea la base de datos SQLite | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/GianfrancoLozada/proyecto-vinos-ia/blob/main/notebooks/01_crear_base_datos.ipynb) |
| `02_analisis_vinos_ia.ipynb` – Pandas, visualizaciones y modelo de IA | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/GianfrancoLozada/proyecto-vinos-ia/blob/main/notebooks/02_analisis_vinos_ia.ipynb) |

## Contenido del repositorio

| Requisito de la actividad | Archivo |
|---|---|
| Dataset inicial | [`data/raw/wine_inicial.csv`](data/raw/wine_inicial.csv) |
| SQL de la base de datos | [`database/01_schema.sql`](database/01_schema.sql) · [`02_inserts.sql`](database/02_inserts.sql) · [`03_consultas.sql`](database/03_consultas.sql) |
| Script / notebook que genera la base de datos | [`scripts/crear_base_datos.py`](scripts/crear_base_datos.py) · [`notebooks/01_crear_base_datos.ipynb`](notebooks/01_crear_base_datos.ipynb) |
| Notebook con los pasos de la actividad | [`notebooks/02_analisis_vinos_ia.ipynb`](notebooks/02_analisis_vinos_ia.ipynb) |
| Dataset final | [`data/final/wine_final.csv`](data/final/wine_final.csv) |

## Tecnologías
Python · Jupyter Lab / Google Colab · SQLite · Pandas · Matplotlib · Bokeh · PyGWalker · scikit-learn · Git/GitHub

## Ejecución local
```bash
pip install -r requirements.txt
python scripts/generar_datos_iniciales.py   # (opcional) regenera el CSV y 02_inserts.sql
python scripts/crear_base_datos.py          # crea database/vinos.db
jupyter lab                                 # abrir notebooks/02_analisis_vinos_ia.ipynb
```

## Fuente de datos
Aeberhard, S., & Forina, M. (1992). *Wine* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5PC7J
