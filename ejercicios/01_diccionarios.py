# Representación de dos cuentas mediante diccionarios
cuenta_1 = {"titular": "Ana Pérez", "saldo": 1000.0}
cuenta_2 = {"titular": "Luis Gómez", "saldo": 500.0}


def depositar(cuenta, monto):
    """Agrega el monto al saldo si es mayor que cero."""
    if monto > 0:
        cuenta["saldo"] += monto
        return True
    return False


# Pruebas: depósito válido en cuenta_1 e inválido en cuenta_2
resultado_1 = depositar(cuenta_1, 250.0)
resultado_2 = depositar(cuenta_2, -50.0)

print(f"Depósito en cuenta 1 exitoso: {resultado_1} | Saldo actual: {cuenta_1['saldo']}")
print(f"Depósito en cuenta 2 exitoso: {resultado_2} | Saldo actual: {cuenta_2['saldo']}")