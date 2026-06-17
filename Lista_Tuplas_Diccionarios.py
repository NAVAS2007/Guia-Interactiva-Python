# EJERCICIO 5 - LISTAS, TUPLAS Y DICCIONARIOS

# LISTAS: SE PUEDEN MODIFICAR
alumnos = ['Ana', 'Carlos', 'Maria', 'Pedro']
alumnos.append('Lucia')  # Agregar un alumno
alumnos.remove('Carlos')  # Eliminar un alumno
alumnos.sort()  # Ordenar la lista
print("Lista de alumnos:", alumnos)

# TUPLAS: INMUTABLES (COORDENADAS, FECHAS)
coordenadas = (13.6929, -89.2182)  # Latitud y longitud de San Salvador
print(f"Lat: {coordenadas[0]} | Lon: {coordenadas[1]}")

# DICCIONARIOS: CLAVE-VALOR
estudiante = {
    'nombre': 'Cristian Navas',
    'edad': 18,
    'notas': [9, 8.5, 10, 7, 9.5],
    'activo': True
}

promedio = sum(estudiante['notas']) / len(estudiante['notas'])
print(f"Estudiante: {estudiante['nombre']} - Promedio: {promedio:.2f}")

# LIST COMPREHENSION: CUADRADOS DE NÚMEROS PARES
pares_cuadrados = [x**2 for x in range(1, 11) if x % 2 == 0]
print(f"Cuadrados de números pares:", pares_cuadrados)

# DICCIONARIO DE ALUMNOS CON NOTAS
clase = {'Ana': 9.5, 'Luis': 7.2, 'Sofia': 8.8, 'Diego': 5.5}
aprobados = {k: v for k, v in clase.items() if v >= 6}
print("Aprobados:", aprobados)