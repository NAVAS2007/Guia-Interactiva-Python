# EJERCICIO 2 - ENTRADA DE DATOS Y CONDICIONALES

#SOLICITAR DATOS AL USUARIO
nombre = input("Ingrese su nombre: ")
edad = int(input("Ingrese su edad: "))
nota = float(input("Ingrese su nota (0-10): "))

# EVALUACIÓN DE NOTA
if nota >= 9:
    calificacion = "Excelente"
elif nota >= 7:
    calificacion = "Bueno"
elif nota >= 5:
    calificacion = "Aprobado"
else:
    calificacion = "Reprobado"

# CLASIFICACIÓN POR EDAD
if edad < 13:
    categoria = "Niño"
elif edad < 18:
    categoria = "Adolescente"
else:
    categoria = "Adulto"

print(f"\n--- RESULTADO PARA {nombre} ---")
print(f"Categoría: {categoria}")
print(f"Nota {nota} - {calificacion}")