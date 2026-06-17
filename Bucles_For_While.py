# EJERCICIO 3 - BUCLES FOR Y WHILE

# --- BUCLE FOR: TABLA DE MULTIPLICAR ---
numero = int(input("Ingrese un número para mostrar su tabla de multiplicar: "))
print(f"Tabla de multiplicar del {numero}:")
for i in range(1, 13):  # del 1 al 12
    print(f"{numero} x {i:2} = {numero * i:3}")

# --- FOR CON LISTA ---
frutas = ["manzana", "banana", "uva", "mango", "piña"]
print("\nLista de frutas disponibles:")
for i, fruta in enumerate(frutas, start=1):
    print(f"{i}. {fruta.capitalize()}")

# --- WHILE: ADIVINA EL NÚMERO ---
import random
secreto = random.randint(1, 20)
intentos = 0
print("\n¡Adivina el número (1-20):")
while True:
    guess = int(input("Tu numero: "))
    intentos += 1
    if guess < secreto:
        print("Demasiado bajo. Intenta de nuevo.")
    elif guess > secreto:
        print("Demasiado alto. Intenta de nuevo.")
    else:
        print(f"¡Correcto! El número era {secreto}. Lo lograste en {intentos} intentos.")
        break