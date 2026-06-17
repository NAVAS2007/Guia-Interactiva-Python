# EJERCICIO 7 ARCHIVOS - EXCEPCIONES

import csv  
import os   

ARCHIVO = 'estudiantes.csv'  # Archivo para guardar los estudiantes y sus notas

def guardar_estudiantes(nombre, nota):
    modo = "a" if os.path.exists(ARCHIVO) else "w"  
    with open(ARCHIVO, modo, newline='', encoding='utf-8') as f:
        writer = csv.writer(f)  # 
        if modo == "w":
            writer.writerow(["Nombre", "Nota"])
        writer.writerow([nombre, nota])
    print(f"{nombre} guardado correctamente (nota).")

def leer_estudiantes():
    try:
        with open(ARCHIVO, "r", newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)  
            for row in reader:
                print(f"{row['Nombre']:20} - Nota: {row['Nota']}")
    except FileNotFoundError:  
        print("No hay datos aún. Agrega estudiantes primero.")
    except Exception as e:  
        print(f"Ocurrió un error: {e}")

# PROGRAMA PRINCIPAL
guardar_estudiantes("Cristian Navas", 9.5)
guardar_estudiantes("Ana Gómez", 7.2)
guardar_estudiantes("Luis Pérez", 8.8)
leer_estudiantes() 