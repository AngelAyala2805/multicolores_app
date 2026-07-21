import sqlite3

DB_PATH = 'pigmentos.db'

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pigmentos (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre      TEXT    NOT NULL,
            tonalidad   REAL    NOT NULL,
            brillo      REAL    NOT NULL,
            resistencia REAL    NOT NULL,
            costo       REAL    NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def insertar_pigmento(nombre, tonalidad, brillo, resistencia, costo):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO pigmentos (nombre, tonalidad, brillo, resistencia, costo)
        VALUES (?, ?, ?, ?, ?)
    ''', (nombre, tonalidad, brillo, resistencia, costo))
    conn.commit()
    conn.close()

def obtener_pigmentos():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM pigmentos ORDER BY id ASC')
    filas = cursor.fetchall()
    conn.close()

    pigmentos = [dict(fila) for fila in filas]
    return pigmentos

def eliminar_pigmento(id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM pigmentos WHERE id = ?', (id,))
    conn.commit()
    conn.close()
