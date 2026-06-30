# 🚍 Sistema de Base de Datos - Metropolitano de Lima

Proyecto del curso Bases de Datos I - Grupo 6

## 📋 Descripción

Sistema de base de datos para gestionar la información del Metropolitano de Lima, incluyendo usuarios, tarjetas, validaciones, recargas, estaciones, buses, rutas y personal.

## 📊 Volúmenes de Datos

| Volumen | Registros | Archivo Python |
|---------|-----------|----------------|
| 1K | ~3,790 | `python/generar_datos_1k.py` |
| 10K | ~18,950 | `python/generar_datos_10k.py` |
| 100K | ~88,500 | `python/generar_datos_100k.py` |
| 1M | ~885,000 | `python/generar_datos_1m.py` |

## 🚀 Instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/tu-usuario/metropolitano-bd.git
cd metropolitano-bd

# 2. Crear entorno virtual
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate  # Windows

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Crear base de datos
createdb -U postgres metropolitano

# 5. Ejecutar scripts SQL
psql -U postgres -d metropolitano -f sql/01_creacion_tablas.sql
psql -U postgres -d metropolitano -f sql/02_datos_referencia.sql

# 6. Generar datos (elegir volumen)
python python/generar_datos_1k.py
# o
python python/generar_datos_10k.py
# o
python python/generar_datos_100k.py
# o
python python/generar_datos_1m.py