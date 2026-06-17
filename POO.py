#EJERCICIO 6 - PROGRAMACIÓN ORIENTADA A OBJETOS (POO)

class Persona:
    especie = "Homo Sapiens"  # Atributo de clase
    
    def __init__(self, nombre, edad):
        self.nombre = nombre  # Atributo de instancia
        self.edad = edad      # Atributo de instancia
    
    def presentarse(self):
        return f"Soy {self.nombre}, tengo {self.edad} años."
    
    def __str__(self):
        return f"Persona({self.nombre})"  


class Estudiante(Persona):  # Hereda de Persona
    def __init__(self, nombre, edad, grado):
        super().__init__(nombre, edad)  
        self.grado = grado              
        self.notas = []                 
    
    @property
    def promedio(self):
        return sum(self.notas)/len(self.notas) if self.notas else 0
    
    def presentarse(self):  # Override
        base = super().presentarse()
        return f"{base} | Curso: {self.grado} | Prom: {self.promedio:.1f}"


# ---CREAR OBJETOS---
e1 = Estudiante("Cristian Navas", 18, "3° Año Bachillerato Técnico")
for n in [9.5, 8.0, 10, 7.5, 9.0]:
    e1.notas.append(n)  
print(e1.presentarse())