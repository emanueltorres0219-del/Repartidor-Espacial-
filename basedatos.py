import sqlite3

# 🔹 Conecta y crea las tablas si no existen
def conectar_bd():
    conn = sqlite3.connect("ranking.db")
    cursor = conn.cursor()

    # Tabla de jugadores
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS jugadores (
            id_jugador INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            fecha_registro DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Tabla de dificultades
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS dificultades (
            id_dificultad INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL
        )
    """)

    # Asegurar que las 3 dificultades existan
    cursor.executemany("""
        INSERT OR IGNORE INTO dificultades (id_dificultad, nombre)
        VALUES (?, ?)
    """, [(1, 'Fácil'), (2, 'Medio'), (3, 'Difícil')])

    # Tabla de puntajes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS puntajes (
            id_puntaje INTEGER PRIMARY KEY AUTOINCREMENT,
            id_jugador INTEGER NOT NULL,
            id_dificultad INTEGER NOT NULL,
            puntaje INTEGER NOT NULL,
            fecha DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Relaciones foráneas (solo se añaden una vez)
    try:
        cursor.execute("""
            ALTER TABLE puntajes
            ADD CONSTRAINT fk_jugador
            FOREIGN KEY (id_jugador)
            REFERENCES jugadores (id_jugador)
            ON DELETE CASCADE ON UPDATE CASCADE
        """)
    except sqlite3.OperationalError:
        pass

    try:
        cursor.execute("""
            ALTER TABLE puntajes
            ADD CONSTRAINT fk_dificultad
            FOREIGN KEY (id_dificultad)
            REFERENCES dificultades (id_dificultad)
            ON DELETE CASCADE ON UPDATE CASCADE
        """)
    except sqlite3.OperationalError:
        pass

    conn.commit()
    return conn


def crear_bd():
    conn = conectar_bd()
    conn.close()


# 🔹 Inserta un puntaje asociado al jugador y dificultad
def insertar_puntaje(nombre, puntaje, dificultad_id):
    conn = conectar_bd()
    cursor = conn.cursor()

    # Buscar jugador existente
    cursor.execute("SELECT id_jugador FROM jugadores WHERE nombre = ?", (nombre,))
    jugador = cursor.fetchone()

    if jugador:
        id_jugador = jugador[0]
    else:
        cursor.execute("INSERT INTO jugadores (nombre) VALUES (?)", (nombre,))
        id_jugador = cursor.lastrowid

    # Insertar puntaje con dificultad
    cursor.execute("""
        INSERT INTO puntajes (id_jugador, id_dificultad, puntaje)
        VALUES (?, ?, ?)
    """, (id_jugador, dificultad_id, puntaje))

    conn.commit()
    conn.close()


# 🔹 Obtiene los mejores puntajes filtrando por dificultad
def obtener_mejores_puntajes(dificultad_id=None, limit=10):
    conn = sqlite3.connect("ranking.db")
    cursor = conn.cursor()

    if dificultad_id:
        cursor.execute("""
            SELECT j.nombre, p.puntaje, p.fecha, d.nombre
            FROM puntajes p
            JOIN jugadores j ON p.id_jugador = j.id_jugador
            JOIN dificultades d ON p.id_dificultad = d.id_dificultad
            WHERE p.id_dificultad = ?
            ORDER BY p.puntaje DESC
            LIMIT ?
        """, (dificultad_id, limit))
    else:
        cursor.execute("""
            SELECT j.nombre, p.puntaje, p.fecha, d.nombre
            FROM puntajes p
            JOIN jugadores j ON p.id_jugador = j.id_jugador
            JOIN dificultades d ON p.id_dificultad = d.id_dificultad
            ORDER BY p.puntaje DESC
            LIMIT ?
        """, (limit,))

    resultados = cursor.fetchall()
    conn.close()
    return resultados
