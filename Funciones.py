# EJERCICIO 4 - FUNCIONES

# FUNCIÓN BÁSICA
def saludar(nombre, saludo="Hola"):
    return f"{saludo}, {nombre}! Bienvenido a la programación en Python."

# FUNCIÓN MATEMÁTICA
def calcular_promedio(*notas):
    """Recibe cualquier cantidad de notas"""
    if not notas:
        return 0
    return sum(notas) / len(notas)

# FUCNIÓN CON MÚLTIPLES RETORNOS
def analizar_lista(numeros):
    return min(numeros), max(numeros), sum(numeros)/len(numeros)

# === USAR LAS FUNCIONES ===
print(saludar("Navas"))
print(saludar("Navas", "¡Bienvenido!")) 

prom = calcular_promedio(8.5, 9.0, 7.5, 10, 8.0)
print(f"El promedio de las notas es: {prom:.2f}")

nums = [4, 7, 2, 9, 1, 5, 8]
mn, mx, av = analizar_lista(nums)
print(f"Mínimo: {mn} | Máximo: {mx} | Promedio: {av:.1f}")

# LAMBDA: FUNCIÓN EN UNA SOLA LINEA
cuadrado = lambda x: x ** 2
doble = lambda x: x * 2
lista = [1, 2, 3, 4, 5]
cuadrados = list(map(cuadrado, lista))
print("Cuadrados:", cuadrados)