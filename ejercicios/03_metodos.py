class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            return True
        return False

    def retirar(self, monto):
        if 0 < monto <= self.saldo:
            self.saldo -= monto
            return True
        return False

    def consultar_saldo(self):
        return self.saldo


# Casos de prueba fijos con saldo inicial de 500
cuenta = CuentaBancaria("Elena Torres", 500)
print(f"Saldo inicial de {cuenta.titular}: {cuenta.consultar_saldo()}")

# 1. Depositar 100 (Válido -> True, saldo pasa a 600)
exito_dep = cuenta.depositar(100)
print(f"depositar(100) -> Retorno: {exito_dep} | Saldo: {cuenta.consultar_saldo()}")

# 2. Retirar 200 (Válido -> True, saldo pasa a 400)
exito_ret1 = cuenta.retirar(200)
print(f"retirar(200)   -> Retorno: {exito_ret1} | Saldo: {cuenta.consultar_saldo()}")

# 3. Retirar 600 (Inválido: supera el saldo de 400 -> False, saldo se mantiene en 400)
exito_ret2 = cuenta.retirar(600)
if not exito_ret2:
    print("Error: Fondos insuficientes o monto inválido para retirar 600.")
print(f"retirar(600)   -> Retorno: {exito_ret2} | Saldo: {cuenta.consultar_saldo()}")