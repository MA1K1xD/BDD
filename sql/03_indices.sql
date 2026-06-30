-- ============================================================
-- ÍNDICES PARA LA TABLA Validacion
-- ============================================================

-- Índice funcional compuesto: cubre el GROUP BY de C1 completo
-- sin acceder a la tabla base (index-only scan)
CREATE INDEX idx_validacion_fecha_estacion_opt
    ON Validacion(DATE(timestamp), id_estacion);

-- Índice compuesto para C2: JOIN con Bus y filtro de hora
CREATE INDEX idx_validacion_bus_timestamp
    ON Validacion(id_bus, timestamp);

-- Índice compuesto para C3: JOIN + SUM(costo) + DATE en un solo indice
CREATE INDEX idx_validacion_tarjeta_costo_ts
    ON Validacion(id_tarjeta, timestamp, costo);

-- Índice compuesto para C4 (con UNION ALL): cada subquery lo usa
-- de forma independiente; reemplaza el OR en el WHERE original
CREATE INDEX idx_validacion_estacion_timestamp
    ON Validacion(id_estacion, timestamp);

-- ============================================================
-- ÍNDICES PARA LA TABLA Tarjeta
-- ============================================================

-- Covering index para C3: el GROUP BY por tipo no necesita
-- ir a la tabla base; id_tarjeta queda disponible para el JOIN
CREATE INDEX idx_tarjeta_tipo_covering
    ON Tarjeta(tipo) INCLUDE (id_tarjeta);

-- ============================================================
-- ÍNDICES PARA LA TABLA Asignacion_Bus_Ruta
-- ============================================================

-- Índice para C5: cubre el GROUP BY y COUNT DISTINCT de buses
CREATE INDEX idx_abr_ruta_turno_bus
    ON Asignacion_Bus_Ruta(id_ruta, id_turno, id_bus);

-- ============================================================
-- ÍNDICES PARA LA TABLA Asignacion_Conductor_Bus
-- ============================================================

-- Índice para C5: cubre el COUNT DISTINCT de conductores
-- sin necesidad de acceder a la tabla Conductor
CREATE INDEX idx_acb_bus_turno_conductor
    ON Asignacion_Conductor_Bus(id_bus, id_turno, dni_conductor);

-- ============================================================
-- ÍNDICES PARA LA TABLA Recarga
-- ============================================================

-- Covering index para C6: resuelve JOIN + COUNT + SUM(monto)
-- sin heap scan; timestamp disponible para ordenamiento
CREATE INDEX idx_recarga_tarjeta_covering
    ON Recarga(id_tarjeta) INCLUDE (monto, timestamp);

-- Índice BRIN para C6 en volúmenes 1M+: muy liviano para
-- columnas temporales correlacionadas con el orden de inserción
CREATE INDEX idx_recarga_brin_timestamp
    ON Recarga USING BRIN(timestamp);