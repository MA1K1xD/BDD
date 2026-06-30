"""
SISTEMA DE BASE DE DATOS - METROPOLITANO DE LIMA
Script de generación de datos sintéticos - VOLUMEN 1M
Curso: Bases de Datos I - Grupo 6

VOLUMENES:
- Personas: 50,000
- Usuarios: 30,000
- Operadores: 5,000
- Limpieza: 3,000
- Conductores: 6,000
- Administradores: 1,000
- Tarjetas: 40,000
- Validaciones: 500,000
- Recargas: 250,000
TOTAL: ~885,000 registros
"""

import psycopg2
import random
import datetime
from faker import Faker
from tqdm import tqdm
import time

# ============================================================
# CONFIGURACIÓN
# ============================================================
DB_CONFIG = {
    'dbname': 'metropolitano',
    'user': 'postgres',
    'password': 'tu_contraseña',  # CAMBIA ESTO
    'host': 'localhost',
    'port': '5432'
}

# ============================================================
# VOLUMEN 1M (~885,000 registros totales)
# ============================================================
VOLUMENES = {
    'personas': 50000,
    'usuarios': 30000,
    'operadores': 5000,
    'limpieza': 3000,
    'conductores': 6000,
    'administradores': 1000,
    'tarjetas': 40000,
    'validaciones': 500000,
    'recargas': 250000,
}

# ============================================================
# CONTROL DE DUPLICADOS
# ============================================================
correos_usados = set()
dnis_usados = set()
tarjetas_usadas = set()

def generar_dni():
    """Genera un DNI peruano válido y único (8 dígitos)"""
    for _ in range(10000):
        dni = str(random.randint(10000000, 99999999))
        if dni not in dnis_usados:
            dnis_usados.add(dni)
            return dni
    dni = str(int(time.time() * 1000) % 90000000 + 10000000)
    dnis_usados.add(dni)
    return dni

def generar_correo_unico(faker):
    """Genera un correo único usando timestamp"""
    dominios = ['gmail.com', 'hotmail.com', 'yahoo.com', 'outlook.com', 'example.org']
    
    for _ in range(1000):
        timestamp = int(time.time() * 1000) + random.randint(1, 1000000)
        nombre = f"user_{timestamp}_{random.randint(1, 9999)}"
        correo = f"{nombre}@{random.choice(dominios)}"
        
        if correo not in correos_usados:
            correos_usados.add(correo)
            return correo
    
    import uuid
    correo = f"user_{uuid.uuid4().hex[:8]}@{random.choice(dominios)}"
    correos_usados.add(correo)
    return correo

def generar_id_tarjeta():
    """Genera un ID de tarjeta único de máximo 15 caracteres"""
    for _ in range(1000):
        timestamp = str(int(time.time() * 1000) % 1000000000)
        random_part = str(random.randint(10000, 99999))
        letter = random.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
        id_tarjeta = f"{timestamp}{random_part}{letter}"
        
        if len(id_tarjeta) > 15:
            id_tarjeta = id_tarjeta[:15]
        
        while len(id_tarjeta) < 5:
            id_tarjeta += random.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789')
        
        if id_tarjeta not in tarjetas_usadas:
            tarjetas_usadas.add(id_tarjeta)
            return id_tarjeta
    
    import uuid
    id_tarjeta = uuid.uuid4().hex[:15].upper()
    tarjetas_usadas.add(id_tarjeta)
    return id_tarjeta

def generar_persona(faker):
    """Genera una persona con datos aleatorios"""
    dni = generar_dni()
    
    sexo = random.choice(['M', 'F'])
    if sexo == 'M':
        nombres = faker.first_name_male()
    else:
        nombres = faker.first_name_female()
    
    return {
        'dni': dni,
        'nombres': nombres,
        'apellidos': faker.last_name(),
        'fecha_nacimiento': faker.date_of_birth(minimum_age=18, maximum_age=75),
        'sexo': sexo
    }

def generar_usuario(faker, dni):
    """Genera un usuario con correo único"""
    return {
        'dni': dni,
        'fecha_registro': faker.date_between(start_date='-5y', end_date='today'),
        'telefono': faker.phone_number()[:15],
        'correo': generar_correo_unico(faker)
    }

def generar_tarjeta(faker, dni_usuario):
    """Genera una tarjeta"""
    tipos = ['Normal', 'Estudiante', 'Adulto Mayor']
    probs = [0.60, 0.30, 0.10]
    tipo = random.choices(tipos, weights=probs)[0]
    
    fecha_emision = faker.date_between(start_date='-3y', end_date='today')
    fecha_vencimiento = fecha_emision + datetime.timedelta(days=random.randint(730, 1825))
    
    estado = random.choices(['Activa', 'Activa', 'Activa', 'Activa', 'Bloqueada', 'Vencida'], 
                            weights=[0.7, 0.1, 0.05, 0.05, 0.05, 0.05])[0]
    
    return {
        'id_tarjeta': generar_id_tarjeta(),
        'dni_usuario': dni_usuario,
        'tipo': tipo,
        'saldo': round(random.uniform(0, 50), 2),
        'fecha_emision': fecha_emision,
        'fecha_vencimiento': fecha_vencimiento,
        'estado': estado
    }

def generar_validacion(faker, id_tarjeta, tipo_tarjeta, fecha_desde, fecha_hasta):
    """Genera una validación"""
    if isinstance(fecha_desde, datetime.date) and not isinstance(fecha_desde, datetime.datetime):
        fecha_desde = datetime.datetime.combine(fecha_desde, datetime.time.min)
    if isinstance(fecha_hasta, datetime.date) and not isinstance(fecha_hasta, datetime.datetime):
        fecha_hasta = datetime.datetime.combine(fecha_hasta, datetime.time.max)
    
    timestamp = faker.date_time_between(start_date=fecha_desde, end_date=fecha_hasta)
    costo = 3.20 if tipo_tarjeta == 'Normal' else 1.60
    
    return {
        'id_tarjeta': id_tarjeta,
        'timestamp': timestamp,
        'costo': costo,
        'id_estacion': random.randint(1, 38),
        'id_bus': random.randint(1, 50)
    }

def generar_recarga(faker, id_tarjeta, fecha_desde, fecha_hasta):
    """Genera una recarga"""
    if isinstance(fecha_desde, datetime.date) and not isinstance(fecha_desde, datetime.datetime):
        fecha_desde = datetime.datetime.combine(fecha_desde, datetime.time.min)
    if isinstance(fecha_hasta, datetime.date) and not isinstance(fecha_hasta, datetime.datetime):
        fecha_hasta = datetime.datetime.combine(fecha_hasta, datetime.time.max)
    
    timestamp = faker.date_time_between(start_date=fecha_desde, end_date=fecha_hasta)
    metodos = ['Efectivo', 'Yape', 'Plín', 'POS']
    
    return {
        'id_tarjeta': id_tarjeta,
        'timestamp': timestamp,
        'monto': round(random.uniform(5, 50), 2),
        'metodo_pago': random.choice(metodos)
    }

def generar_personal(faker, tipo, dni):
    """Genera datos de personal según tipo"""
    if tipo == 'operador':
        return {
            'dni': dni,
            'turno_preferido': random.choice(['Mañana', 'Tarde', 'Noche']),
            'fecha_contratacion': faker.date_between(start_date='-10y', end_date='today'),
            'sueldo': round(random.uniform(1300, 2000), 2)
        }
    elif tipo == 'limpieza':
        return {
            'dni': dni,
            'turno_preferido': random.choice(['Mañana', 'Tarde', 'Noche']),
            'fecha_contratacion': faker.date_between(start_date='-8y', end_date='today'),
            'sueldo': round(random.uniform(1000, 1500), 2)
        }
    elif tipo == 'conductor':
        return {
            'dni': dni,
            'licencia': f"A-{random.randint(10000, 99999)}",
            'fecha_contratacion': faker.date_between(start_date='-12y', end_date='today'),
            'sueldo': round(random.uniform(1800, 2800), 2)
        }
    elif tipo == 'administrador':
        cargos = ['Jefe de Operaciones', 'Supervisor de Flota', 'Coordinador de Personal', 
                  'Analista de Datos', 'Jefe de Mantenimiento']
        return {
            'dni': dni,
            'cargo': random.choice(cargos),
            'fecha_inicio': faker.date_between(start_date='-8y', end_date='today'),
            'nivel_acceso': random.randint(1, 5),
            'sueldo': round(random.uniform(2500, 4500), 2)
        }

def generar_asignaciones(faker, lista_conductores, lista_operadores, lista_limpieza):
    """Genera asignaciones de personal"""
    asignaciones = {
        'bus_ruta': [],
        'conductor_bus': [],
        'operador': [],
        'limpieza': []
    }
    
    # Asignaciones Bus-Ruta (50 buses × 4 rutas × 3 turnos = 600)
    for bus_id in range(1, 51):
        for ruta_id in range(1, 5):
            for turno_id in range(1, 4):
                fecha = faker.date_between(start_date='-30d', end_date='today')
                asignaciones['bus_ruta'].append({
                    'id_bus': bus_id,
                    'id_ruta': ruta_id,
                    'id_turno': turno_id,
                    'fecha_asignacion': fecha
                })
    
    # Asignaciones Conductor-Bus (1 por conductor)
    for dni in lista_conductores:
        bus_id = random.randint(1, 50)
        turno_id = random.randint(1, 3)
        fecha = faker.date_between(start_date='-30d', end_date='today')
        asignaciones['conductor_bus'].append({
            'dni_conductor': dni,
            'id_bus': bus_id,
            'id_turno': turno_id,
            'fecha_asignacion': fecha
        })
    
    # Horarios Operador (1 por operador)
    for dni in lista_operadores:
        estacion_id = random.randint(1, 38)
        turno_id = random.randint(1, 3)
        fecha = faker.date_between(start_date='-30d', end_date='today')
        asignaciones['operador'].append({
            'dni_operador': dni,
            'id_estacion': estacion_id,
            'id_turno': turno_id,
            'fecha': fecha
        })
    
    # Horarios Limpieza (1 por personal)
    for dni in lista_limpieza:
        estacion_id = random.randint(1, 38)
        turno_id = random.randint(1, 3)
        fecha = faker.date_between(start_date='-30d', end_date='today')
        asignaciones['limpieza'].append({
            'dni_limpieza': dni,
            'id_estacion': estacion_id,
            'id_turno': turno_id,
            'fecha': fecha
        })
    
    return asignaciones

def main():
    """Función principal para generar y cargar datos"""
    faker = Faker('es_ES')
    
    print("=" * 70)
    print("🚍 SISTEMA DE BASE DE DATOS - METROPOLITANO DE LIMA")
    print("📊 Generando VOLUMEN 1M (~885,000 registros)")
    print("⏱️  Esto puede tomar varios minutos...")
    print("=" * 70)
    
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        conn.autocommit = True
        cursor = conn.cursor()
        print("✅ Conexión a PostgreSQL exitosa")
    except Exception as e:
        print(f"❌ Error de conexión: {e}")
        return
    
    start_time = time.time()
    
    # ============================================================
    # 1. GENERAR PERSONAS
    # ============================================================
    print("\n📋 1. Generando Personas...")
    personas = []
    dnis_usuarios = []
    dnis_operadores = []
    dnis_limpieza = []
    dnis_conductores = []
    dnis_administradores = []
    
    for _ in tqdm(range(VOLUMENES['personas']), desc="Generando Personas"):
        persona = generar_persona(faker)
        personas.append(persona)
        
        # Asignar roles
        if len(dnis_usuarios) < VOLUMENES['usuarios'] and random.random() < 0.7:
            dnis_usuarios.append(persona['dni'])
        if len(dnis_operadores) < VOLUMENES['operadores'] and random.random() < 0.2:
            dnis_operadores.append(persona['dni'])
        if len(dnis_limpieza) < VOLUMENES['limpieza'] and random.random() < 0.15:
            dnis_limpieza.append(persona['dni'])
        if len(dnis_conductores) < VOLUMENES['conductores'] and random.random() < 0.25:
            dnis_conductores.append(persona['dni'])
        if len(dnis_administradores) < VOLUMENES['administradores'] and random.random() < 0.05:
            dnis_administradores.append(persona['dni'])
    
    # Insertar Personas
    print("   - Insertando en tabla persona...")
    for p in tqdm(personas, desc="Insertando Personas"):
        try:
            cursor.execute("""
                INSERT INTO persona (dni, nombres, apellidos, fecha_nacimiento, sexo)
                VALUES (%s, %s, %s, %s, %s)
            """, (p['dni'], p['nombres'], p['apellidos'], p['fecha_nacimiento'], p['sexo']))
        except psycopg2.errors.UniqueViolation:
            nuevo_dni = generar_dni()
            p['dni'] = nuevo_dni
            cursor.execute("""
                INSERT INTO persona (dni, nombres, apellidos, fecha_nacimiento, sexo)
                VALUES (%s, %s, %s, %s, %s)
            """, (p['dni'], p['nombres'], p['apellidos'], p['fecha_nacimiento'], p['sexo']))
    
    print(f"   ✅ Personas generadas: {len(personas):,}")
    
    # ============================================================
    # 2. GENERAR USUARIOS
    # ============================================================
    print("\n📋 2. Generando Usuarios...")
    
    # Asegurar suficientes personas
    while len(dnis_usuarios) < VOLUMENES['usuarios']:
        dni = generar_dni()
        if dni not in [p['dni'] for p in personas]:
            persona = generar_persona(faker)
            personas.append(persona)
            cursor.execute("""
                INSERT INTO persona (dni, nombres, apellidos, fecha_nacimiento, sexo)
                VALUES (%s, %s, %s, %s, %s)
            """, (persona['dni'], persona['nombres'], persona['apellidos'], 
                  persona['fecha_nacimiento'], persona['sexo']))
            dnis_usuarios.append(dni)
    
    usuarios = []
    for dni in tqdm(dnis_usuarios[:VOLUMENES['usuarios']], desc="Generando Usuarios"):
        usuario = generar_usuario(faker, dni)
        usuarios.append(usuario)
        try:
            cursor.execute("""
                INSERT INTO usuario (dni, fecha_registro, telefono, correo)
                VALUES (%s, %s, %s, %s)
            """, (usuario['dni'], usuario['fecha_registro'], usuario['telefono'], usuario['correo']))
        except psycopg2.errors.UniqueViolation:
            usuario['correo'] = generar_correo_unico(faker)
            cursor.execute("""
                INSERT INTO usuario (dni, fecha_registro, telefono, correo)
                VALUES (%s, %s, %s, %s)
            """, (usuario['dni'], usuario['fecha_registro'], usuario['telefono'], usuario['correo']))
    
    print(f"   ✅ Usuarios generados: {len(usuarios):,}")
    
    # ============================================================
    # 3. GENERAR PERSONAL
    # ============================================================
    print("\n📋 3. Generando Personal...")
    
    # Operadores
    print("   - Operadores...")
    operadores = []
    for dni in tqdm(dnis_operadores[:VOLUMENES['operadores']], desc="Operadores"):
        operador = generar_personal(faker, 'operador', dni)
        operadores.append(operador)
        cursor.execute("""
            INSERT INTO operador (dni, turno_preferido, fecha_contratacion, sueldo)
            VALUES (%s, %s, %s, %s)
        """, (operador['dni'], operador['turno_preferido'], 
              operador['fecha_contratacion'], operador['sueldo']))
    print(f"      ✅ {len(operadores):,} operadores")
    
    # Limpieza
    print("   - Limpieza...")
    limpieza = []
    for dni in tqdm(dnis_limpieza[:VOLUMENES['limpieza']], desc="Limpieza"):
        personal = generar_personal(faker, 'limpieza', dni)
        limpieza.append(personal)
        cursor.execute("""
            INSERT INTO limpieza (dni, turno_preferido, fecha_contratacion, sueldo)
            VALUES (%s, %s, %s, %s)
        """, (personal['dni'], personal['turno_preferido'], 
              personal['fecha_contratacion'], personal['sueldo']))
    print(f"      ✅ {len(limpieza):,} personal de limpieza")
    
    # Conductores
    print("   - Conductores...")
    conductores = []
    for dni in tqdm(dnis_conductores[:VOLUMENES['conductores']], desc="Conductores"):
        conductor = generar_personal(faker, 'conductor', dni)
        conductores.append(conductor)
        cursor.execute("""
            INSERT INTO conductor (dni, licencia, fecha_contratacion, sueldo)
            VALUES (%s, %s, %s, %s)
        """, (conductor['dni'], conductor['licencia'], 
              conductor['fecha_contratacion'], conductor['sueldo']))
    print(f"      ✅ {len(conductores):,} conductores")
    
    # Administradores
    print("   - Administradores...")
    administradores = []
    for dni in tqdm(dnis_administradores[:VOLUMENES['administradores']], desc="Administradores"):
        admin = generar_personal(faker, 'administrador', dni)
        administradores.append(admin)
        cursor.execute("""
            INSERT INTO administrador (dni, cargo, fecha_inicio, nivel_acceso, sueldo)
            VALUES (%s, %s, %s, %s, %s)
        """, (admin['dni'], admin['cargo'], admin['fecha_inicio'], 
              admin['nivel_acceso'], admin['sueldo']))
    print(f"      ✅ {len(administradores):,} administradores")
    
    # ============================================================
    # 4. GENERAR TARJETAS
    # ============================================================
    print("\n📋 4. Generando Tarjetas...")
    
    tarjetas = []
    for _ in tqdm(range(VOLUMENES['tarjetas']), desc="Generando Tarjetas"):
        usuario_dni = random.choice([u['dni'] for u in usuarios])
        tarjeta = generar_tarjeta(faker, usuario_dni)
        tarjetas.append(tarjeta)
        
        try:
            cursor.execute("""
                INSERT INTO tarjeta (id_tarjeta, dni_usuario, tipo, saldo, fecha_emision, fecha_vencimiento, estado)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (tarjeta['id_tarjeta'], tarjeta['dni_usuario'], tarjeta['tipo'],
                  tarjeta['saldo'], tarjeta['fecha_emision'], tarjeta['fecha_vencimiento'],
                  tarjeta['estado']))
        except psycopg2.errors.UniqueViolation:
            tarjeta['id_tarjeta'] = generar_id_tarjeta()
            cursor.execute("""
                INSERT INTO tarjeta (id_tarjeta, dni_usuario, tipo, saldo, fecha_emision, fecha_vencimiento, estado)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (tarjeta['id_tarjeta'], tarjeta['dni_usuario'], tarjeta['tipo'],
                  tarjeta['saldo'], tarjeta['fecha_emision'], tarjeta['fecha_vencimiento'],
                  tarjeta['estado']))
    
    print(f"   ✅ Tarjetas generadas: {len(tarjetas):,}")
    
    # ============================================================
    # 5. GENERAR RECARGAS
    # ============================================================
    print("\n📋 5. Generando Recargas...")
    
    tarjetas_activas = [t for t in tarjetas if t['estado'] == 'Activa']
    print(f"   - Tarjetas activas: {len(tarjetas_activas):,}")
    
    recargas = []
    for _ in tqdm(range(VOLUMENES['recargas']), desc="Generando Recargas"):
        if not tarjetas_activas:
            break
        
        tarjeta = random.choice(tarjetas_activas)
        recarga = generar_recarga(faker, tarjeta['id_tarjeta'], 
                                   tarjeta['fecha_emision'], tarjeta['fecha_vencimiento'])
        recargas.append(recarga)
        
        cursor.execute("""
            INSERT INTO recarga (id_tarjeta, timestamp, monto, metodo_pago)
            VALUES (%s, %s, %s, %s)
        """, (recarga['id_tarjeta'], recarga['timestamp'], 
              recarga['monto'], recarga['metodo_pago']))
    
    print(f"   ✅ Recargas generadas: {len(recargas):,}")
    
    # ============================================================
    # 6. GENERAR VALIDACIONES
    # ============================================================
    print("\n📋 6. Generando Validaciones...")
    
    validaciones = []
    for _ in tqdm(range(VOLUMENES['validaciones']), desc="Generando Validaciones"):
        if not tarjetas_activas:
            break
        
        tarjeta = random.choice(tarjetas_activas)
        validacion = generar_validacion(faker, tarjeta['id_tarjeta'], 
                                         tarjeta['tipo'], tarjeta['fecha_emision'], 
                                         tarjeta['fecha_vencimiento'])
        validaciones.append(validacion)
        
        cursor.execute("""
            INSERT INTO validacion (id_tarjeta, timestamp, costo, id_estacion, id_bus)
            VALUES (%s, %s, %s, %s, %s)
        """, (validacion['id_tarjeta'], validacion['timestamp'], 
              validacion['costo'], validacion['id_estacion'], validacion['id_bus']))
    
    print(f"   ✅ Validaciones generadas: {len(validaciones):,}")
    
    # ============================================================
    # 7. GENERAR ASIGNACIONES
    # ============================================================
    print("\n📋 7. Generando Asignaciones...")
    
    lista_conductores = [c['dni'] for c in conductores]
    lista_operadores = [o['dni'] for o in operadores]
    lista_limpieza = [l['dni'] for l in limpieza]
    
    asignaciones = generar_asignaciones(faker, lista_conductores, lista_operadores, lista_limpieza)
    
    # Bus-Ruta
    print("   - Asignaciones Bus-Ruta...")
    for a in tqdm(asignaciones['bus_ruta'], desc="Bus-Ruta"):
        cursor.execute("""
            INSERT INTO asignacion_bus_ruta (id_bus, id_ruta, id_turno, fecha_asignacion)
            VALUES (%s, %s, %s, %s)
        """, (a['id_bus'], a['id_ruta'], a['id_turno'], a['fecha_asignacion']))
    print(f"      ✅ {len(asignaciones['bus_ruta']):,} asignaciones Bus-Ruta")
    
    # Conductor-Bus
    print("   - Asignaciones Conductor-Bus...")
    for a in tqdm(asignaciones['conductor_bus'], desc="Conductor-Bus"):
        cursor.execute("""
            INSERT INTO asignacion_conductor_bus (dni_conductor, id_bus, id_turno, fecha_asignacion)
            VALUES (%s, %s, %s, %s)
        """, (a['dni_conductor'], a['id_bus'], a['id_turno'], a['fecha_asignacion']))
    print(f"      ✅ {len(asignaciones['conductor_bus']):,} asignaciones Conductor-Bus")
    
    # Horarios Operador
    print("   - Horarios Operador...")
    for a in tqdm(asignaciones['operador'], desc="Horario Operador"):
        cursor.execute("""
            INSERT INTO horario_operador (dni_operador, id_estacion, id_turno, fecha)
            VALUES (%s, %s, %s, %s)
        """, (a['dni_operador'], a['id_estacion'], a['id_turno'], a['fecha']))
    print(f"      ✅ {len(asignaciones['operador']):,} horarios de operadores")
    
    # Horarios Limpieza
    print("   - Horarios Limpieza...")
    for a in tqdm(asignaciones['limpieza'], desc="Horario Limpieza"):
        cursor.execute("""
            INSERT INTO horario_limpieza (dni_limpieza, id_estacion, id_turno, fecha)
            VALUES (%s, %s, %s, %s)
        """, (a['dni_limpieza'], a['id_estacion'], a['id_turno'], a['fecha']))
    print(f"      ✅ {len(asignaciones['limpieza']):,} horarios de limpieza")
    
    # ============================================================
    # 8. RESUMEN FINAL
    # ============================================================
    elapsed_time = time.time() - start_time
    
    print("\n" + "=" * 70)
    print("📊 RESUMEN DE DATOS GENERADOS - VOLUMEN 1M")
    print("=" * 70)
    print(f"  ⏱️  Tiempo de ejecución: {elapsed_time:.2f} segundos")
    print("")
    
    cursor.execute("""
        SELECT 'Personas' as Tabla, COUNT(*) FROM persona
        UNION ALL SELECT 'Usuarios', COUNT(*) FROM usuario
        UNION ALL SELECT 'Operadores', COUNT(*) FROM operador
        UNION ALL SELECT 'Limpieza', COUNT(*) FROM limpieza
        UNION ALL SELECT 'Conductores', COUNT(*) FROM conductor
        UNION ALL SELECT 'Administradores', COUNT(*) FROM administrador
        UNION ALL SELECT 'Tarjetas', COUNT(*) FROM tarjeta
        UNION ALL SELECT 'Validaciones', COUNT(*) FROM validacion
        UNION ALL SELECT 'Recargas', COUNT(*) FROM recarga
        UNION ALL SELECT 'Estaciones', COUNT(*) FROM estacion
        UNION ALL SELECT 'Buses', COUNT(*) FROM bus
        UNION ALL SELECT 'Rutas', COUNT(*) FROM ruta
        UNION ALL SELECT 'Turnos', COUNT(*) FROM turno
        UNION ALL SELECT 'Asignaciones Bus-Ruta', COUNT(*) FROM asignacion_bus_ruta
        UNION ALL SELECT 'Asignaciones Conductor-Bus', COUNT(*) FROM asignacion_conductor_bus
        UNION ALL SELECT 'Horarios Operador', COUNT(*) FROM horario_operador
        UNION ALL SELECT 'Horarios Limpieza', COUNT(*) FROM horario_limpieza
        ORDER BY 2 DESC
    """)
    
    for row in cursor.fetchall():
        print(f"  {row[0]:<25} {row[1]:>10,}")
    
    cursor.execute("""
        SELECT 
            (SELECT COUNT(*) FROM persona) +
            (SELECT COUNT(*) FROM usuario) +
            (SELECT COUNT(*) FROM operador) +
            (SELECT COUNT(*) FROM limpieza) +
            (SELECT COUNT(*) FROM conductor) +
            (SELECT COUNT(*) FROM administrador) +
            (SELECT COUNT(*) FROM tarjeta) +
            (SELECT COUNT(*) FROM validacion) +
            (SELECT COUNT(*) FROM recarga) +
            (SELECT COUNT(*) FROM estacion) +
            (SELECT COUNT(*) FROM bus) +
            (SELECT COUNT(*) FROM ruta) +
            (SELECT COUNT(*) FROM turno) +
            (SELECT COUNT(*) FROM asignacion_bus_ruta) +
            (SELECT COUNT(*) FROM asignacion_conductor_bus) +
            (SELECT COUNT(*) FROM horario_operador) +
            (SELECT COUNT(*) FROM horario_limpieza)
    """)
    
    total = cursor.fetchone()[0]
    print("-" * 40)
    print(f"  {'TOTAL GENERAL':<25} {total:>10,}")
    print("=" * 70)
    
    cursor.close()
    conn.close()
    print("\n✅ ¡CARGA COMPLETADA EXITOSAMENTE!")

if __name__ == "__main__":
    main()