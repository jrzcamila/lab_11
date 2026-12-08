class Persona:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = max(0, edad)
        self.carrera = carrera

    def es_mayor_de_edad(self):
        return self.edad >= 18


def obtener_mayor_edad(lista_personas):
    """Extensión opcional: devuelve el objeto Persona con mayor edad."""
    if not lista_personas:
        return None
    mayor = lista_personas[0]
    for p in lista_personas:
        if p.edad > mayor.edad:
            mayor = p
    return mayor


# Lista con cuatro objetos
personas = [
    Persona("Valeria", 19, "Ingeniería"),
    Persona("Andrés", 17, "Medicina"),
    Persona("Camila", 22, "Ingeniería"),
    Persona("Mateo", 18, "Arquitectura"),
]

# 1. Imprimir nombres y contar mayores de edad
mayores_de_edad = 0
suma_edades = 0

print("Nombres registrados:")
for persona in personas:
    print(f"- {persona.nombre} ({persona.edad} años)")
    suma_edades += persona.edad
    if persona.es_mayor_de_edad():
        mayores_de_edad += 1

# 2. Lista filtrada por carrera (ej. Ingeniería)
carrera_objetivo = "Ingeniería"
filtrados_carrera = [p for p in personas if p.carrera == carrera_objetivo]

# 3. Promedio de edad evitando división entre cero
if len(personas) > 0:
    promedio_edad = suma_edades / len(personas)
else:
    promedio_edad = 0.0

print(f"\nCantidad de mayores de edad: {mayores_de_edad}")
print(f"Estudiantes de {carrera_objetivo}: {[p.nombre for p in filtrados_carrera]}")
print(f"Promedio de edad: {promedio_edad:.2f} años")

# Prueba de la extensión opcional
persona_mayor = obtener_mayor_edad(personas)
if persona_mayor:
    print(f"Persona de mayor edad: {persona_mayor.nombre} ({persona_mayor.edad} años)")