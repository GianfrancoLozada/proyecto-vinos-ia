-- =====================================================================
--  Archivo : 03_consultas.sql
--  Objetivo: Consultar información de las dos entidades (cultivar y
--            muestra). Estas mismas consultas se ejecutan desde Pandas
--            con pd.read_sql() en el notebook 02_analisis_vinos_ia.ipynb
-- =====================================================================

-- Q1. Todos los cultivares (entidad 1)
SELECT * FROM cultivar;

-- Q2. Primeras muestras (entidad 2)
SELECT * FROM muestra ORDER BY muestra_id LIMIT 10;

-- Q3. Muestras con los datos de su cultivar (JOIN de ambas entidades)
SELECT m.muestra_id, m.codigo, c.nombre AS cultivar, c.uva, c.cuerpo
FROM   muestra m
JOIN   cultivar c ON c.cultivar_id = m.cultivar_id
ORDER  BY m.muestra_id;

-- Q4. Cantidad de muestras por cultivar (JOIN + GROUP BY)
SELECT c.nombre AS cultivar, c.uva, COUNT(m.muestra_id) AS total_muestras
FROM   cultivar c
LEFT JOIN muestra m ON m.cultivar_id = c.cultivar_id
GROUP  BY c.cultivar_id
ORDER  BY total_muestras DESC;

-- Q5. Búsqueda filtrada: muestras de vinos de cuerpo 'Alto'
SELECT m.codigo, c.nombre AS cultivar, c.cuerpo
FROM   muestra m
JOIN   cultivar c ON c.cultivar_id = m.cultivar_id
WHERE  c.cuerpo = 'Alto';

-- Q6. Uso de la vista que une ambas entidades
SELECT * FROM v_muestra_cultivar WHERE cultivar = 'Barbera' LIMIT 5;
