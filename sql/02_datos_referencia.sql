-- ============================================================
-- SCRIPT 02: DATOS DE REFERENCIA
-- Estaciones, Buses, Rutas, Turnos
-- ============================================================

-- ============================================================
-- 1. TURNOS
-- ============================================================
INSERT INTO turno (id_turno, nombre, hora_inicio, hora_fin) VALUES
(1, 'Mañana', '05:00:00', '13:00:00'),
(2, 'Tarde', '13:00:00', '21:00:00'),
(3, 'Noche', '21:00:00', '05:00:00')
ON CONFLICT (id_turno) DO NOTHING;

-- ============================================================
-- 2. ESTACIONES (38 estaciones del Metropolitano)
-- ============================================================
INSERT INTO estacion (nombre, distrito, capacidad, aforo_actual) VALUES
('Naranjal', 'Independencia', 500, 0),
('Izaguirre', 'San Martín de Porres', 400, 0),
('Pacífico', 'San Martín de Porres', 350, 0),
('Tomás Valle', 'San Martín de Porres', 450, 0),
('El Ángel', 'Rímac', 300, 0),
('Caquetá', 'Rímac', 400, 0),
('Ramón Castilla', 'Cercado de Lima', 350, 0),
('Colmena', 'Cercado de Lima', 500, 0),
('México', 'Cercado de Lima', 400, 0),
('Manco Cápac', 'La Victoria', 300, 0),
('Gamarra', 'La Victoria', 450, 0),
('24 de Mayo', 'La Victoria', 350, 0),
('Bolognesi', 'La Victoria', 300, 0),
('Unión', 'Lince', 350, 0),
('Plaza de Armas', 'Lince', 400, 0),
('Matellini', 'San Isidro', 500, 0),
('Canaval y Moreyra', 'San Isidro', 400, 0),
('Aramburú', 'San Isidro', 350, 0),
('Angamos', 'Surquillo', 500, 0),
('Benavides', 'Miraflores', 400, 0),
('Ricardo Palma', 'Miraflores', 350, 0),
('Ayacucho', 'San Borja', 300, 0),
('Cabitos', 'San Borja', 350, 0),
('Javier Prado', 'San Borja', 400, 0),
('Canada', 'San Borja', 350, 0),
('Arriola', 'La Victoria', 400, 0),
('Parque Industrial', 'La Victoria', 300, 0),
('Estadio Nacional', 'Cercado de Lima', 450, 0),
('Virgen de Fátima', 'Cercado de Lima', 350, 0),
('Pizarro', 'Cercado de Lima', 300, 0),
('Plaza de Armas - Lima', 'Cercado de Lima', 400, 0),
('Jirón de la Unión', 'Cercado de Lima', 350, 0),
('Paseo de la República', 'Cercado de Lima', 500, 0),
('Lince', 'Lince', 400, 0),
('San Borja Norte', 'San Borja', 450, 0),
('San Borja Sur', 'San Borja', 400, 0),
('La Cultura', 'San Borja', 350, 0),
('Aviación', 'San Borja', 400, 0)
ON CONFLICT (id_estacion) DO NOTHING;

-- ============================================================
-- 3. RUTAS
-- ============================================================
INSERT INTO ruta (nombre, tipo, horario_inicio, horario_fin) VALUES
('Troncal Norte-Sur', 'Troncal', '05:00:00', '23:00:00'),
('Expreso Norte', 'Expreso', '05:30:00', '22:00:00'),
('Expreso Sur', 'Expreso', '05:30:00', '22:00:00'),
('Troncal Sur-Norte', 'Troncal', '05:00:00', '23:00:00')
ON CONFLICT (id_ruta) DO NOTHING;

-- ============================================================
-- 4. BUSES (50 buses)
-- ============================================================
INSERT INTO bus (placa, modelo, anio, capacidad, estado_operativo) VALUES
('B101A', 'Mercedes-Benz', 2020, 80, 'Operativo'),
('B102B', 'Mercedes-Benz', 2020, 80, 'Operativo'),
('B103C', 'Mercedes-Benz', 2021, 80, 'Operativo'),
('B104D', 'Mercedes-Benz', 2021, 80, 'Operativo'),
('B105E', 'Mercedes-Benz', 2022, 80, 'Operativo'),
('B106F', 'Mercedes-Benz', 2022, 80, 'Operativo'),
('B107G', 'Scania', 2020, 90, 'Operativo'),
('B108H', 'Scania', 2020, 90, 'Operativo'),
('B109I', 'Scania', 2021, 90, 'Operativo'),
('B110J', 'Scania', 2021, 90, 'Operativo'),
('B111K', 'Scania', 2022, 90, 'Operativo'),
('B112L', 'Volvo', 2020, 85, 'Operativo'),
('B113M', 'Volvo', 2020, 85, 'Operativo'),
('B114N', 'Volvo', 2021, 85, 'Operativo'),
('B115O', 'Volvo', 2021, 85, 'Operativo'),
('B116P', 'Volvo', 2022, 85, 'Operativo'),
('B117Q', 'Volvo', 2022, 85, 'Operativo'),
('B118R', 'Mercedes-Benz', 2019, 80, 'Operativo'),
('B119S', 'Mercedes-Benz', 2019, 80, 'Mantenimiento'),
('B120T', 'Mercedes-Benz', 2019, 80, 'Operativo'),
('B121U', 'Scania', 2019, 90, 'Operativo'),
('B122V', 'Scania', 2019, 90, 'Operativo'),
('B123W', 'Scania', 2019, 90, 'Mantenimiento'),
('B124X', 'Volvo', 2019, 85, 'Operativo'),
('B125Y', 'Volvo', 2019, 85, 'Operativo'),
('B126Z', 'Mercedes-Benz', 2020, 80, 'Operativo'),
('B127A', 'Mercedes-Benz', 2020, 80, 'Operativo'),
('B128B', 'Scania', 2020, 90, 'Operativo'),
('B129C', 'Scania', 2020, 90, 'Operativo'),
('B130D', 'Volvo', 2020, 85, 'Operativo'),
('B131E', 'Volvo', 2020, 85, 'Operativo'),
('B132F', 'Mercedes-Benz', 2021, 80, 'Operativo'),
('B133G', 'Mercedes-Benz', 2021, 80, 'Operativo'),
('B134H', 'Scania', 2021, 90, 'Operativo'),
('B135I', 'Scania', 2021, 90, 'Operativo'),
('B136J', 'Volvo', 2021, 85, 'Operativo'),
('B137K', 'Volvo', 2021, 85, 'Operativo'),
('B138L', 'Mercedes-Benz', 2022, 80, 'Operativo'),
('B139M', 'Mercedes-Benz', 2022, 80, 'Operativo'),
('B140N', 'Scania', 2022, 90, 'Operativo'),
('B141O', 'Scania', 2022, 90, 'Operativo'),
('B142P', 'Volvo', 2022, 85, 'Operativo'),
('B143Q', 'Volvo', 2022, 85, 'Operativo'),
('B144R', 'Mercedes-Benz', 2020, 80, 'Operativo'),
('B145S', 'Mercedes-Benz', 2020, 80, 'Operativo'),
('B146T', 'Scania', 2020, 90, 'Mantenimiento'),
('B147U', 'Scania', 2020, 90, 'Operativo'),
('B148V', 'Volvo', 2020, 85, 'Operativo'),
('B149W', 'Volvo', 2020, 85, 'Operativo'),
('B150X', 'Mercedes-Benz', 2021, 80, 'Operativo')
ON CONFLICT (id_bus) DO NOTHING;

-- ============================================================
-- VERIFICAR DATOS DE REFERENCIA
-- ============================================================
\echo '============================================================'
\echo '✅ DATOS DE REFERENCIA CARGADOS'
\echo '============================================================'
SELECT 'Turnos' as Tabla, COUNT(*) as Cantidad FROM turno
UNION ALL SELECT 'Estaciones', COUNT(*) FROM estacion
UNION ALL SELECT 'Rutas', COUNT(*) FROM ruta
UNION ALL SELECT 'Buses', COUNT(*) FROM bus
ORDER BY Cantidad DESC;