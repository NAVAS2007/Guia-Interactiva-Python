# EJERCICIO 8 - BASES DE DATOS - SQL LITE

import sqlite3
import os

# Eliminar base de datos existente si existe
if os.path.exists('colegio.db'):
    os.remove('colegio.db')
    print("Base de datos anterior eliminada")

# 1 CONECTAR / CREAR BASE DE DATOS
conn = sqlite3.connect('colegio.db')
cursor = conn.cursor()

# 2 CREAR TABLA (ahora sí se creará limpia)
cursor.execute('''
CREATE TABLE IF NOT EXISTS estudiantes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    grado TEXT NOT NULL,
    nota REAL
)
''')

# 3 INSERTAR DATOS
datos = [
    ('Cristian Navas', '3° Bachillerato', 9.5),
    ('Ana Gómez', '2° Bachillerato', 7.2),
    ('Luis Pérez', '1° Bachillerato', 8.8),
    ('María López', '3° Bachillerato', 5.5)
]
cursor.executemany('INSERT INTO estudiantes (nombre, grado, nota) VALUES (?,?,?)', datos)
conn.commit()

# 4. LEER DATOS
cursor.execute('SELECT * FROM estudiantes ORDER BY nota DESC')
print("ID | Nombre                          | Grado                | Nota")
print("-" * 65)
for row in cursor.fetchall():
    id_, nom, grado, nota = row[0], row[1], row[2], row[3]
    print(f"{id_:<3}| {nom:<18} | {grado:<20} | {nota}")

# 5. CONSULTA FILTRADA
cursor.execute('SELECT nombre, nota FROM estudiantes WHERE nota > 6')
print("\nAprobados:", [row[0] for row in cursor.fetchall()])

conn.close()