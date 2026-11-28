# Clasificación de vinos con Inteligencia Artificial usando software libre

**Curso:** Herramientas para Inteligencia Artificial · **Actividad:** Trabajo académico final escrito (AAAB1)
**Autor:** Gianfranco Lozada · **Fecha:** noviembre de 2026
**Repositorio:** https://github.com/GianfrancoLozada/proyecto-vinos-ia

**Contenido**
1. [Introducción](#1-introducción)
2. [Marco teórico de las tecnologías y librerías usadas](#2-marco-teórico-de-las-tecnologías-y-librerías-usadas)
3. [Descripción del dataset usado](#3-descripción-del-dataset-usado)
4. [Descripción de los pasos realizados en el proyecto](#4-descripción-de-los-pasos-realizados-en-el-proyecto)
   - [4.1 Descripción de las visualizaciones generadas](#41-descripción-de-las-visualizaciones-generadas)
5. [Conclusiones](#5-conclusiones)
6. [Bibliografía](#6-bibliografía)

---

## 1. Introducción

La Inteligencia Artificial (IA) depende de datos bien recolectados, integrados y comprendidos antes de entrenar cualquier modelo. Este proyecto desarrolla una aplicación sencilla de IA que **identifica el cultivar de un vino tinto italiano (Barolo, Grignolino o Barbera) a partir de su análisis químico**, recorriendo el ciclo completo de un proyecto de datos: recolección, almacenamiento, consulta, análisis, visualización y modelado.

El trabajo se realizó íntegramente con herramientas de **software libre** y en una **plataforma colaborativa** (Jupyter Lab / Google Colab con el código versionado en GitHub). Se usan dos fuentes de datos con orígenes distintos:

- un archivo **CSV** con las 13 mediciones químicas de 178 muestras de vino, y
- una **base de datos relacional SQLite** con dos entidades (`cultivar` y `muestra`) que contiene a qué cultivar pertenece cada muestra.

Ninguna fuente por sí sola permite entrenar el modelo: el CSV no tiene la etiqueta y la base de datos no tiene las mediciones. Por eso, la integración de ambas con **Pandas** es un paso central del proyecto. Luego se exploran los datos con **Matplotlib**, **Bokeh** y **PyGWalker**, y se entrena un clasificador con **scikit-learn**.

**Objetivos**
- Construir una base de datos relacional con su script de creación (DDL), de ingreso de datos (DML) y de consultas.
- Consumir ambos datasets con Pandas e integrarlos en un único dataset analítico.
- Generar visualizaciones estáticas e interactivas que expliquen las diferencias entre cultivares.
- Entrenar y evaluar un modelo de IA que clasifique nuevas muestras.

---

## 2. Marco teórico de las tecnologías y librerías usadas

| Tecnología | Tipo | Uso en el proyecto |
|---|---|---|
| **Python 3** | Lenguaje de programación (licencia PSF) | Lenguaje base de todo el proyecto. |
| **Jupyter Lab / Google Colab** | Plataforma de notebooks | Entorno colaborativo donde se ejecutan los notebooks; Colab permite abrirlos directamente desde GitHub sin instalar nada. |
| **Git y GitHub** | Control de versiones y colaboración | Almacena el código, los datos y esta wiki; permite trabajar en equipo y llevar historial de cambios. |
| **SQLite / SQL** | Motor de base de datos relacional (dominio público) | Guarda el segundo dataset en dos entidades relacionadas. |
| **sqlite3** | Módulo estándar de Python | Conecta Python con la base de datos y ejecuta los scripts SQL. |
| **Pandas** | Librería de manipulación de datos (BSD) | Lee el CSV (`read_csv`), consulta la BD (`read_sql`), une los datos (`merge`) y genera el dataset final. |
| **Matplotlib** | Librería de visualización estática (PSF-compatible) | Gráficos de barras, histogramas, cajas, correlación, dispersión, matriz de confusión e importancia de variables. |
| **Bokeh** | Librería de visualización interactiva (BSD) | Gráficos web con zoom, *tooltips* y leyenda interactiva. |
| **PyGWalker** | Interfaz de análisis visual (Apache 2.0) | Convierte un DataFrame en una interfaz tipo Tableau para explorar arrastrando campos. |
| **scikit-learn** | Librería de aprendizaje automático (BSD) | Entrena, valida y compara los modelos de IA. |

**Conceptos de IA aplicados**

- **Aprendizaje supervisado – clasificación:** el modelo aprende, a partir de ejemplos etiquetados, una función que asigna cada muestra a una clase (cultivar).
- **Regresión logística multinomial:** modelo lineal que estima la probabilidad de pertenecer a cada clase. Se combina con `StandardScaler` porque las variables tienen escalas muy distintas (p. ej. prolina ≈ 1000 y matiz ≈ 1).
- **Random Forest:** conjunto de árboles de decisión entrenados sobre submuestras de los datos; su votación reduce el sobreajuste y permite medir la **importancia de cada variable** (Breiman, 2001).
- **Evaluación:** división entrenamiento/prueba estratificada (75 % / 25 %), **validación cruzada de 5 particiones**, exactitud, precisión, *recall*, F1 y **matriz de confusión**.

---

## 3. Descripción del dataset usado

### 3.1 Origen

Se usa el dataset público **Wine** del *UCI Machine Learning Repository* (Aeberhard & Forina, 1992). Contiene el análisis químico de **178 vinos** producidos en la misma región de Italia (Piamonte) a partir de **tres cultivares**. Según la documentación original (paquete PARVUS de Forina et al.), las clases corresponden a **Barolo**, **Grignolino** y **Barbera**. El dataset se obtiene de scikit-learn (`sklearn.datasets.load_wine`), que incluye una copia del original, mediante el script `scripts/generar_datos_iniciales.py`.

### 3.2 Dataset 1 – CSV: `data/raw/wine_inicial.csv`

178 filas × 14 columnas, sin valores nulos ni duplicados.

| Columna | Descripción |
|---|---|
| `muestra_id` | Identificador de la muestra (llave para unir con la base de datos) |
| `alcohol` | Grado alcohólico (% vol.) |
| `acido_malico` | Ácido málico |
| `ceniza` | Contenido de ceniza |
| `alcalinidad_ceniza` | Alcalinidad de la ceniza |
| `magnesio` | Magnesio |
| `fenoles_totales` | Fenoles totales |
| `flavonoides` | Fenoles flavonoides |
| `fenoles_no_flavonoides` | Fenoles no flavonoides |
| `proantocianinas` | Proantocianinas |
| `intensidad_color` | Intensidad de color |
| `matiz` | Matiz (tono) |
| `od280_od315` | Relación de absorbancia OD280/OD315 de vinos diluidos |
| `prolina` | Prolina (aminoácido) |

### 3.3 Dataset 2 – Base de datos SQLite: `database/vinos.db`

```
cultivar (1) ────< (N) muestra
```

**Entidad `cultivar`** (3 registros)

| Atributo | Tipo | Restricción | Descripción |
|---|---|---|---|
| `cultivar_id` | INTEGER | PK | Clase original del dataset (1, 2, 3) |
| `nombre` | TEXT | NOT NULL, UNIQUE | Barolo, Grignolino, Barbera |
| `uva` | TEXT | NOT NULL | Uva principal (Nebbiolo, Grignolino, Barbera) |
| `region` / `pais` | TEXT | NOT NULL | Piamonte, Italia |
| `color` | TEXT | DEFAULT 'Tinto' | Tipo de vino |
| `cuerpo` | TEXT | CHECK (Ligero, Medio, Alto) | Cuerpo del vino |
| `descripcion` | TEXT | — | Descripción enológica |

**Entidad `muestra`** (178 registros)

| Atributo | Tipo | Restricción | Descripción |
|---|---|---|---|
| `muestra_id` | INTEGER | PK | Llave que une con el CSV |
| `codigo` | TEXT | NOT NULL, UNIQUE | Código legible (p. ej. `BRL-001`) |
| `cultivar_id` | INTEGER | FK → `cultivar`, índice | Cultivar al que pertenece la muestra |

Además se crea el índice `idx_muestra_cultivar` y la vista `v_muestra_cultivar`, que une ambas entidades.

**Distribución de clases:** Barolo 59 · Grignolino 71 · Barbera 48 muestras.

### 3.4 Dataset final: `data/final/wine_final.csv`

178 filas × 22 columnas: la unión de ambos datasets más tres columnas generadas por el modelo: `conjunto` (entrenamiento/prueba), `prediccion_cv` (cultivar predicho con validación cruzada) y `acierto` (si la predicción coincide con el cultivar real).

---

## 4. Descripción de los pasos realizados en el proyecto

**Estructura del repositorio**

```
proyecto-vinos-ia/
├── data/
│   ├── raw/wine_inicial.csv          ← dataset inicial (CSV)
│   └── final/wine_final.csv          ← dataset final
├── database/
│   ├── 01_schema.sql                 ← creación de la base de datos (DDL)
│   ├── 02_inserts.sql                ← ingreso de información (DML)
│   ├── 03_consultas.sql              ← consultas a ambas entidades
│   └── vinos.db                      ← base de datos SQLite
├── scripts/
│   ├── generar_datos_iniciales.py    ← genera el CSV y 02_inserts.sql
│   └── crear_base_datos.py           ← crea vinos.db desde los .sql
├── notebooks/
│   ├── 01_crear_base_datos.ipynb     ← notebook que genera la base de datos
│   └── 02_analisis_vinos_ia.ipynb    ← notebook principal de la actividad
├── img/                              ← gráficos exportados
└── requirements.txt
```

**Paso 1 – Preparación del entorno.** Los notebooks se abren en Google Colab desde el botón *Open in Colab* (o en Jupyter Lab). La primera celda detecta si se ejecuta en Colab; en ese caso clona el repositorio e instala `bokeh` y `pygwalker`.

**Paso 2 – Generación del dataset inicial.** `generar_datos_iniciales.py` extrae el dataset Wine, traduce los nombres de columnas al español, asigna `muestra_id` y separa la información en dos: las mediciones químicas van al CSV y la etiqueta (cultivar) va a `02_inserts.sql`.

**Paso 3 – Creación de la base de datos.** El notebook `01_crear_base_datos.ipynb` (o el script `crear_base_datos.py`) ejecuta `01_schema.sql`, que crea las tablas con llave primaria, llave foránea, restricción `CHECK`, índice y vista, y luego `02_inserts.sql`, que ingresa los datos de ambas entidades dentro de una transacción. Al final verifica el conteo de registros, la integridad referencial y que la llave foránea rechace una muestra con un cultivar inexistente.

**Paso 4 – Carga del CSV con Pandas.** Se lee con `pd.read_csv()` y se revisan tipos (`info`), estadísticas (`describe`), nulos, duplicados y unicidad de `muestra_id`.

**Paso 5 – Consulta de la base de datos con Pandas.** Con `pd.read_sql()` se ejecutan las consultas de `03_consultas.sql`: cada entidad por separado, un `JOIN` entre `muestra` y `cultivar`, un conteo con `GROUP BY` y una consulta parametrizada (`WHERE c.cuerpo = ?`).

**Paso 6 – Integración.** Se unen ambos datasets con `pd.merge(..., on="muestra_id", validate="one_to_one")`, lo que da 178 filas sin pérdidas ni duplicados.

**Paso 7 – Análisis descriptivo.** Se calcula el promedio de cada variable por cultivar. Destacan: Barolo tiene la mayor **prolina** (≈ 1116 frente a ≈ 520 y ≈ 630) y más **flavonoides** (≈ 2.98); Barbera tiene la mayor **intensidad de color** (≈ 7.40) y los menores flavonoides (≈ 0.78); Grignolino tiene el menor grado alcohólico (≈ 12.3 %).

**Paso 8 – Visualizaciones** con Matplotlib, Bokeh y PyGWalker (detalle en 4.1).

**Paso 9 – Modelo de IA.** Se dividen los datos en entrenamiento (133) y prueba (45) de forma estratificada y se comparan dos modelos:

| Modelo | Exactitud en prueba | Exactitud con validación cruzada (5 particiones) |
|---|---|---|
| Regresión Logística + StandardScaler | 1.000 | 0.983 |
| Random Forest (300 árboles) | 1.000 | 0.983 |

Ambos obtienen el mismo rendimiento; se elige la **Regresión Logística** por ser más simple e interpretable. Se implementa la función `clasificar_vino()`, que recibe el análisis químico de una muestra nueva y devuelve la probabilidad de cada cultivar (en el ejemplo del notebook: Barolo con 99.8 %).

**Paso 10 – Dataset final.** Se agregan las columnas `conjunto`, `prediccion_cv` y `acierto`, y se exporta `data/final/wine_final.csv`. Con validación cruzada solo 3 de las 178 muestras se clasifican mal (GRG-010 y GRG-025 como Barbera, y BRB-005 como Grignolino).

### 4.1 Descripción de las visualizaciones generadas

**Matplotlib**

1. **Muestras por cultivar (barras).** Muestra que las clases están razonablemente balanceadas (59 / 71 / 48), por lo que la exactitud es una métrica adecuada.
   ![Muestras por cultivar](https://raw.githubusercontent.com/GianfrancoLozada/proyecto-vinos-ia/main/img/01_muestras_por_cultivar.png)

2. **Histograma del alcohol por cultivar.** Grignolino se concentra entre 11.5 % y 12.5 %, mientras que Barolo supera el 13 %; Barbera queda en una posición intermedia y se solapa con Barolo.
   ![Histograma alcohol](https://raw.githubusercontent.com/GianfrancoLozada/proyecto-vinos-ia/main/img/02_histograma_alcohol.png)

3. **Diagramas de caja (flavonoides, prolina e intensidad de color).** Cada variable separa bien a un cultivar: los flavonoides distinguen a Barbera (valores bajos), la prolina a Barolo (valores altos) y la intensidad de color a Grignolino (valores bajos).
   ![Diagramas de caja](https://raw.githubusercontent.com/GianfrancoLozada/proyecto-vinos-ia/main/img/03_boxplots.png)

4. **Matriz de correlación.** Muestra relaciones fuertes entre flavonoides, fenoles totales y OD280/OD315 (r entre 0.70 y 0.86), lo que indica que miden información química parecida.
   ![Correlación](https://raw.githubusercontent.com/GianfrancoLozada/proyecto-vinos-ia/main/img/04_correlacion.png)

5. **Dispersión flavonoides vs. intensidad de color.** Con solo dos variables ya se ven tres grupos casi separados, lo que anticipa el buen rendimiento del modelo.
   ![Dispersión](https://raw.githubusercontent.com/GianfrancoLozada/proyecto-vinos-ia/main/img/05_dispersion_flavonoides_color.png)

6. **Matriz de confusión (Regresión Logística).** En el conjunto de prueba las 45 muestras se clasifican correctamente.
   ![Matriz de confusión](https://raw.githubusercontent.com/GianfrancoLozada/proyecto-vinos-ia/main/img/08_matriz_confusion.png)

7. **Importancia de variables (Random Forest).** Las variables más útiles son flavonoides, prolina, intensidad de color, OD280/OD315 y alcohol, lo que coincide con el análisis exploratorio.
   ![Importancia](https://raw.githubusercontent.com/GianfrancoLozada/proyecto-vinos-ia/main/img/09_importancia_variables.png)

**Bokeh (interactivas)** – también exportadas como HTML en `img/`.

8. **Dispersión prolina vs. alcohol.** Al pasar el cursor se ven el código, el cultivar y los valores de cada muestra; al hacer clic en la leyenda se oculta un cultivar. Muestra que Barolo combina alto alcohol y alta prolina.
9. **Perfil químico estandarizado (barras agrupadas).** Compara el *z-score* promedio de seis variables por cultivar, de modo que variables con escalas distintas se ven en un mismo gráfico. Resume el "perfil" de cada vino: Barolo con prolina y flavonoides altos, Barbera con ácido málico e intensidad de color altos y matiz bajo, y Grignolino con alcohol e intensidad de color bajos.

**PyGWalker**

10. **Exploración libre tipo Tableau.** Se carga el dataset integrado en la interfaz de PyGWalker, donde se pueden crear gráficos arrastrando campos (por ejemplo, `flavonoides` en X, `prolina` en Y y `cultivar` en color), aplicar filtros y cambiar el tipo de gráfico sin escribir código. En la captura se construyó una dispersión de flavonoides (X) vs. prolina (Y) coloreada por cultivar: Barolo se ubica arriba a la derecha (prolina y flavonoides altos), Barbera a la izquierda (flavonoides bajos) y Grignolino abajo al centro (prolina baja).
   ![PyGWalker](https://raw.githubusercontent.com/GianfrancoLozada/proyecto-vinos-ia/main/img/10_pygwalker_flavonoides_prolina.png)

---

## 5. Conclusiones

1. **La integración de fuentes heterogéneas es clave en IA.** Separar las mediciones (CSV) de las etiquetas (base de datos) obligó a unir ambas fuentes con una llave común. Pandas facilitó consumir las dos con una misma estructura (`DataFrame`) y validar la unión.
2. **Un buen diseño de base de datos protege la calidad de los datos.** Las llaves primaria y foránea, la restricción `CHECK` y la transacción en los INSERT evitaron registros huérfanos o inválidos; se comprobó que la BD rechaza una muestra con un cultivar inexistente.
3. **La visualización guía el modelado.** Los gráficos de Matplotlib y Bokeh mostraron, antes de entrenar, que flavonoides, prolina e intensidad de color separan los cultivares; luego la importancia de variables del Random Forest lo confirmó.
4. **El modelo de IA logra un rendimiento muy alto.** La Regresión Logística clasificó correctamente el 100 % del conjunto de prueba y el 98.3 % en validación cruzada (175 de 178 muestras). Como el dataset es pequeño y muy separable, en un caso real convendría validar con muestras de otras cosechas o regiones.
5. **El software libre y las plataformas colaborativas permiten proyectos reproducibles.** Con GitHub + Colab cualquier persona puede abrir los notebooks, recrear la base de datos y obtener los mismos resultados sin licencias ni instalaciones complejas.

---

## 6. Bibliografía

- Aeberhard, S., & Forina, M. (1992). *Wine* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5PC7J
- Bokeh Development Team. (2024). *Bokeh: Python library for interactive visualization*. https://bokeh.org
- Breiman, L. (2001). Random forests. *Machine Learning, 45*(1), 5–32. https://doi.org/10.1023/A:1010933404324
- Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering, 9*(3), 90–95. https://doi.org/10.1109/MCSE.2007.55
- Kanaries. (2024). *PyGWalker: Turn your pandas dataframe into an interactive UI for visual analysis*. GitHub. https://github.com/Kanaries/pygwalker
- Kluyver, T., Ragan-Kelley, B., Pérez, F., Granger, B., Bussonnier, M., Frederic, J., ... Willing, C. (2016). Jupyter Notebooks – a publishing format for reproducible computational workflows. En F. Loizides & B. Schmidt (Eds.), *Positioning and Power in Academic Publishing* (pp. 87–90). IOS Press.
- McKinney, W. (2010). Data structures for statistical computing in Python. En *Proceedings of the 9th Python in Science Conference* (pp. 56–61). https://doi.org/10.25080/Majora-92bf1922-00a
- Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., ... Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830.
- Python Software Foundation. (2024). *sqlite3 — DB-API 2.0 interface for SQLite databases*. https://docs.python.org/3/library/sqlite3.html
- SQLite. (2024). *SQLite documentation*. https://www.sqlite.org/docs.html
