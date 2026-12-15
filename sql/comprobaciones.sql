-- Comprobaciones de calidad sobre la tabla `datos` ya limpia.
-- Cada consulta tiene que devolver 0 filas: si devuelve alguna, hay algo que revisar.
-- Cambiad estas tres por las que tengan sentido con vuestros datos.

-- Una fila por día: no hay fechas repetidas
SELECT fecha, COUNT(*) AS veces
FROM datos
GROUP BY fecha
HAVING COUNT(*) > 1;

-- No hay préstamos vacíos ni negativos
SELECT *
FROM datos
WHERE prestamos IS NULL
   OR prestamos < 0;

-- El tipo de día solo toma los valores esperados
SELECT *
FROM datos
WHERE tipo_dia NOT IN ('laborable', 'fin de semana');
