-- =====================================================================
--  Proyecto: Clasificación de vinos con Inteligencia Artificial
--  Archivo : 01_schema.sql
--  Motor   : SQLite 3
--  Objetivo: Crear la estructura de la base de datos "vinos.db".
--
--  Modelo entidad-relación
--    cultivar (1) ────< (N) muestra
--
--  * cultivar : variedad de vino (Barolo, Grignolino, Barbera) y sus
--               características enológicas.
--  * muestra  : cada una de las 178 muestras analizadas en laboratorio;
--               indica a qué cultivar pertenece. Sus mediciones químicas
--               están en el CSV data/raw/wine_inicial.csv (columna
--               muestra_id), que se une con esta tabla desde Pandas.
-- =====================================================================

PRAGMA foreign_keys = ON;

-- Se eliminan los objetos si ya existen para que el script sea re-ejecutable
DROP VIEW  IF EXISTS v_muestra_cultivar;
DROP TABLE IF EXISTS muestra;
DROP TABLE IF EXISTS cultivar;

-- ---------------------------------------------------------------------
--  Entidad 1: cultivar
-- ---------------------------------------------------------------------
CREATE TABLE cultivar (
    cultivar_id  INTEGER PRIMARY KEY,                -- 1, 2, 3 (clase original del dataset)
    nombre       TEXT    NOT NULL UNIQUE,            -- Barolo, Grignolino, Barbera
    uva          TEXT    NOT NULL,                   -- variedad de uva principal
    region       TEXT    NOT NULL,
    pais         TEXT    NOT NULL,
    color        TEXT    NOT NULL DEFAULT 'Tinto',
    cuerpo       TEXT    NOT NULL
                 CHECK (cuerpo IN ('Ligero', 'Medio', 'Alto')),
    descripcion  TEXT
);

-- ---------------------------------------------------------------------
--  Entidad 2: muestra
-- ---------------------------------------------------------------------
CREATE TABLE muestra (
    muestra_id   INTEGER PRIMARY KEY,                -- enlaza con el CSV
    codigo       TEXT    NOT NULL UNIQUE,            -- ej. BRL-001
    cultivar_id  INTEGER NOT NULL,
    FOREIGN KEY (cultivar_id) REFERENCES cultivar (cultivar_id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
);

-- Índice para acelerar las consultas y JOIN por cultivar
CREATE INDEX idx_muestra_cultivar ON muestra (cultivar_id);

-- ---------------------------------------------------------------------
--  Vista: une ambas entidades (se usa desde Pandas con read_sql)
-- ---------------------------------------------------------------------
CREATE VIEW v_muestra_cultivar AS
SELECT  m.muestra_id,
        m.codigo,
        c.cultivar_id,
        c.nombre  AS cultivar,
        c.uva,
        c.region,
        c.cuerpo
FROM    muestra  m
JOIN    cultivar c ON c.cultivar_id = m.cultivar_id;
