-- ============================================================
-- BASE DE DATOS: METROPOLITANO DE LIMA
-- SCRIPT 01: CREACIÓN DE TABLAS
-- ============================================================

-- Eliminar tablas si existen (orden inverso por dependencias)
DROP TABLE IF EXISTS horario_limpieza CASCADE;
DROP TABLE IF EXISTS horario_operador CASCADE;
DROP TABLE IF EXISTS asignacion_conductor_bus CASCADE;
DROP TABLE IF EXISTS asignacion_bus_ruta CASCADE;
DROP TABLE IF EXISTS recarga CASCADE;
DROP TABLE IF EXISTS validacion CASCADE;
DROP TABLE IF EXISTS tarjeta CASCADE;
DROP TABLE IF EXISTS usuario CASCADE;
DROP TABLE IF EXISTS administrador CASCADE;
DROP TABLE IF EXISTS conductor CASCADE;
DROP TABLE IF EXISTS limpieza CASCADE;
DROP TABLE IF EXISTS operador CASCADE;
DROP TABLE IF EXISTS persona CASCADE;
DROP TABLE IF EXISTS turno CASCADE;
DROP TABLE IF EXISTS ruta CASCADE;
DROP TABLE IF EXISTS bus CASCADE;
DROP TABLE IF EXISTS estacion CASCADE;

-- ============================================================
-- TABLA: Persona (superclase)
-- ============================================================
CREATE TABLE persona (
    dni VARCHAR(8) PRIMARY KEY,
    nombres VARCHAR(50) NOT NULL,
    apellidos VARCHAR(50) NOT NULL,
    fecha_nacimiento DATE NOT NULL,
    sexo CHAR(1) CHECK (sexo IN ('M', 'F'))
);

-- ============================================================
-- TABLA: Turno
-- ============================================================
CREATE TABLE turno (
    id_turno SERIAL PRIMARY KEY,
    nombre VARCHAR(20) NOT NULL CHECK (nombre IN ('Mañana', 'Tarde', 'Noche')),
    hora_inicio TIME NOT NULL,
    hora_fin TIME NOT NULL
);

-- ============================================================
-- TABLA: Estacion
-- ============================================================
CREATE TABLE estacion (
    id_estacion SERIAL PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL,
    distrito VARCHAR(40),
    capacidad INTEGER NOT NULL CHECK (capacidad > 0),
    aforo_actual INTEGER DEFAULT 0 CHECK (aforo_actual >= 0)
);

-- ============================================================
-- TABLA: Bus
-- ============================================================
CREATE TABLE bus (
    id_bus SERIAL PRIMARY KEY,
    placa VARCHAR(10) NOT NULL UNIQUE,
    modelo VARCHAR(30),
    anio INTEGER CHECK (anio >= 2000),
    capacidad INTEGER NOT NULL CHECK (capacidad BETWEEN 30 AND 120),
    estado_operativo VARCHAR(20) NOT NULL DEFAULT 'Operativo' 
        CHECK (estado_operativo IN ('Operativo', 'Mantenimiento'))
);

-- ============================================================
-- TABLA: Ruta
-- ============================================================
CREATE TABLE ruta (
    id_ruta SERIAL PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL,
    tipo VARCHAR(20) NOT NULL CHECK (tipo IN ('Troncal', 'Expreso')),
    horario_inicio TIME NOT NULL,
    horario_fin TIME NOT NULL
);

-- ============================================================
-- TABLA: Usuario (subclase)
-- ============================================================
CREATE TABLE usuario (
    dni VARCHAR(8) PRIMARY KEY REFERENCES persona(dni) ON DELETE CASCADE,
    fecha_registro DATE NOT NULL DEFAULT CURRENT_DATE,
    telefono VARCHAR(15),
    correo VARCHAR(100) UNIQUE
);

-- ============================================================
-- TABLA: Operador (subclase)
-- ============================================================
CREATE TABLE operador (
    dni VARCHAR(8) PRIMARY KEY REFERENCES persona(dni) ON DELETE CASCADE,
    turno_preferido VARCHAR(20),
    fecha_contratacion DATE NOT NULL,
    sueldo DECIMAL(8,2) DEFAULT 1500.00 CHECK (sueldo >= 0)
);

-- ============================================================
-- TABLA: Limpieza (subclase)
-- ============================================================
CREATE TABLE limpieza (
    dni VARCHAR(8) PRIMARY KEY REFERENCES persona(dni) ON DELETE CASCADE,
    turno_preferido VARCHAR(20),
    fecha_contratacion DATE NOT NULL,
    sueldo DECIMAL(8,2) DEFAULT 1200.00 CHECK (sueldo >= 0)
);

-- ============================================================
-- TABLA: Conductor (subclase)
-- ============================================================
CREATE TABLE conductor (
    dni VARCHAR(8) PRIMARY KEY REFERENCES persona(dni) ON DELETE CASCADE,
    licencia VARCHAR(20) NOT NULL,
    fecha_contratacion DATE NOT NULL,
    sueldo DECIMAL(8,2) DEFAULT 2000.00 CHECK (sueldo >= 0)
);

-- ============================================================
-- TABLA: Administrador (subclase)
-- ============================================================
CREATE TABLE administrador (
    dni VARCHAR(8) PRIMARY KEY REFERENCES persona(dni) ON DELETE CASCADE,
    cargo VARCHAR(30) NOT NULL,
    fecha_inicio DATE NOT NULL,
    nivel_acceso INTEGER CHECK (nivel_acceso BETWEEN 1 AND 5),
    sueldo DECIMAL(8,2) DEFAULT 3000.00 CHECK (sueldo >= 0)
);

-- ============================================================
-- TABLA: Tarjeta
-- ============================================================
CREATE TABLE tarjeta (
    id_tarjeta VARCHAR(15) PRIMARY KEY,
    dni_usuario VARCHAR(8) NOT NULL REFERENCES usuario(dni) ON DELETE CASCADE,
    tipo VARCHAR(20) NOT NULL CHECK (tipo IN ('Normal', 'Estudiante', 'Adulto Mayor')),
    saldo DECIMAL(6,2) NOT NULL DEFAULT 0 CHECK (saldo >= 0),
    fecha_emision DATE NOT NULL,
    fecha_vencimiento DATE NOT NULL,
    estado VARCHAR(15) NOT NULL DEFAULT 'Activa' 
        CHECK (estado IN ('Activa', 'Bloqueada', 'Vencida'))
);

-- ============================================================
-- TABLA: Validacion (entidad débil)
-- ============================================================
CREATE TABLE validacion (
    id_tarjeta VARCHAR(15) NOT NULL REFERENCES tarjeta(id_tarjeta) ON DELETE CASCADE,
    timestamp TIMESTAMP NOT NULL,
    costo DECIMAL(4,2) NOT NULL CHECK (costo IN (1.60, 3.20)),
    id_estacion INTEGER NOT NULL REFERENCES estacion(id_estacion),
    id_bus INTEGER NOT NULL REFERENCES bus(id_bus),
    PRIMARY KEY (id_tarjeta, timestamp)
);

-- ============================================================
-- TABLA: Recarga (entidad débil)
-- ============================================================
CREATE TABLE recarga (
    id_tarjeta VARCHAR(15) NOT NULL REFERENCES tarjeta(id_tarjeta) ON DELETE CASCADE,
    timestamp TIMESTAMP NOT NULL,
    monto DECIMAL(6,2) NOT NULL CHECK (monto > 0),
    metodo_pago VARCHAR(20) NOT NULL 
        CHECK (metodo_pago IN ('Efectivo', 'Yape', 'Plín', 'POS')),
    PRIMARY KEY (id_tarjeta, timestamp)
);

-- ============================================================
-- TABLA: Asignacion Bus - Ruta - Turno (relación ternaria)
-- ============================================================
CREATE TABLE asignacion_bus_ruta (
    id_bus INTEGER NOT NULL REFERENCES bus(id_bus) ON DELETE CASCADE,
    id_ruta INTEGER NOT NULL REFERENCES ruta(id_ruta) ON DELETE CASCADE,
    id_turno INTEGER NOT NULL REFERENCES turno(id_turno) ON DELETE CASCADE,
    fecha_asignacion DATE NOT NULL DEFAULT CURRENT_DATE,
    PRIMARY KEY (id_bus, id_ruta, id_turno, fecha_asignacion)
);

-- ============================================================
-- TABLA: Asignacion Conductor - Bus - Turno (relación ternaria)
-- ============================================================
CREATE TABLE asignacion_conductor_bus (
    dni_conductor VARCHAR(8) NOT NULL REFERENCES conductor(dni) ON DELETE CASCADE,
    id_bus INTEGER NOT NULL REFERENCES bus(id_bus) ON DELETE CASCADE,
    id_turno INTEGER NOT NULL REFERENCES turno(id_turno) ON DELETE CASCADE,
    fecha_asignacion DATE NOT NULL DEFAULT CURRENT_DATE,
    PRIMARY KEY (dni_conductor, id_bus, id_turno, fecha_asignacion)
);

-- ============================================================
-- TABLA: Horario Operador - Estacion - Turno (relación ternaria)
-- ============================================================
CREATE TABLE horario_operador (
    dni_operador VARCHAR(8) NOT NULL REFERENCES operador(dni) ON DELETE CASCADE,
    id_estacion INTEGER NOT NULL REFERENCES estacion(id_estacion) ON DELETE CASCADE,
    id_turno INTEGER NOT NULL REFERENCES turno(id_turno) ON DELETE CASCADE,
    fecha DATE NOT NULL DEFAULT CURRENT_DATE,
    PRIMARY KEY (dni_operador, id_estacion, id_turno, fecha)
);

-- ============================================================
-- TABLA: Horario Limpieza - Estacion - Turno (relación ternaria)
-- ============================================================
CREATE TABLE horario_limpieza (
    dni_limpieza VARCHAR(8) NOT NULL REFERENCES limpieza(dni) ON DELETE CASCADE,
    id_estacion INTEGER NOT NULL REFERENCES estacion(id_estacion) ON DELETE CASCADE,
    id_turno INTEGER NOT NULL REFERENCES turno(id_turno) ON DELETE CASCADE,
    fecha DATE NOT NULL DEFAULT CURRENT_DATE,
    PRIMARY KEY (dni_limpieza, id_estacion, id_turno, fecha)
);

