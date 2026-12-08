class Persona:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        # Validación sencilla: si la edad es negativa, se ajusta a 0 para evitar estados ilógicos
        if edad < 0:
            print(f"Aviso: Edad negativa ({edad}) recibida para {nombre}. Se asignará 0.")
            self.edad = 0
        else:
            self.edad = edad
        self.carrera = carrera

    def presentarse(self):
        return f"Hola, soy {self.nombre}, tengo {self.edad} años y estudio {self.carrera}."

    def cumplir_anios(self):
        self.edad += 1

    def es_mayor_de_edad(self):
        return self.edad >= 18


# Creación de dos personas de distintas carreras
persona_1 = Persona("Sofía", 17, "Ingeniería Informática")
persona_2 = Persona("Diego", 20, "Administración")

print(persona_1.presentarse())
print(persona_2.presentarse())

# Prueba de transición de 17 a 18 años
print(f"\n¿{persona_1.nombre} es mayor de edad con {persona_1.edad}? {persona_1.es_mayor_de_edad()}")
persona_1.cumplir_anios()
print(f"Después de cumplir años ({persona_1.edad}): ¿Es mayor de edad? {persona_1.es_mayor_de_edad()}")

# Prueba de validación con edad negativa
persona_invalida = Persona("Lucas", -5, "Derecho")
print(persona_invalida.presentarse())