# Diferencia entre clase e instancia:
# - La CLASE (CuentaBancaria) es el plano o molde que define qué atributos y comportamientos tendrán las cuentas.
# - La INSTANCIA (cuenta_a, cuenta_b) es cada objeto concreto creado a partir de ese molde con sus propios datos en memoria.


class CuentaBancaria:
    def __init__(self, titular, saldo):
        # 'self' hace referencia a la instancia específica que se está creando o manipulando en ese momento.
        # Permite que cada objeto guarde sus propios atributos sin mezclarse con los de otros objetos.
        self.titular = titular
        self.saldo = saldo


# Creación de dos objetos con datos distintos
cuenta_a = CuentaBancaria("María Rodríguez", 1500.0)
cuenta_b = CuentaBancaria("Carlos Mendoza", 800.0)

print("--- Estado inicial ---")
print(f"Cuenta A -> Titular: {cuenta_a.titular}, Saldo: {cuenta_a.saldo}")
print(f"Cuenta B -> Titular: {cuenta_b.titular}, Saldo: {cuenta_b.saldo}")

# Modificación directa del saldo de un solo objeto
cuenta_a.saldo = 2000.0

print("\n--- Después de modificar solo Cuenta A ---")
print(f"Cuenta A -> Titular: {cuenta_a.titular}, Saldo: {cuenta_a.saldo}")
print(f"Cuenta B -> Titular: {cuenta_b.titular}, Saldo: {cuenta_b.saldo}")