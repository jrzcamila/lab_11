# Preguntas del laboratorio

## Predicciones antes de ejecutar

* **Ejercicio 1 (`01_diccionarios.py`):** Al depositar `250.0` en la primera cuenta (saldo inicial `1000.0`), la función retornará `True` y su saldo pasará a `1250.0`. Al intentar depositar `-50.0` en la segunda cuenta (saldo inicial `500.0`), la validación impedirá la operación, retornará `False` y el saldo permanecerá intacto en `500.0`.
* **Ejercicio 3 (`03_metodos.py`):** Partiendo de un saldo inicial de `500`:
  1. `depositar(100)` será válido, retornará `True` y actualizará el saldo a `600`.
  2. `retirar(200)` será válido, retornará `True` y reducirá el saldo a `400`.
  3. `retirar(600)` superará el saldo disponible (`400`), por lo que retornará `False`, mostrará el mensaje de error y el saldo final quedará en `400`.
* **Ejercicio 4 (`04_persona.py`):** Con `17` años, `es_mayor_de_edad()` retornará `False`; tras llamar a `cumplir_anios()`, la edad pasará a `18` y el método retornará `True`. Si se intenta crear una persona con edad negativa (por ejemplo, `-5`), el constructor interceptará el valor y asignará `0` para evitar un estado inválido.

## ¿Cuál es la diferencia entre una clase y un objeto?

La **clase** es el plano, molde o definición abstracta que especifica qué atributos (datos) y métodos (comportamientos) tendrá un tipo de entidad. Por su parte, un **objeto** (o instancia) es la materialización concreta de esa clase en memoria con valores propios. Por ejemplo, `CuentaBancaria` es la clase, mientras que `cuenta_a` y `cuenta_b` son dos objetos independientes creados a partir de ella, cada uno con su propio titular y saldo.

## ¿Qué significa `self`?

`self` es una referencia a la **propia instancia** que está ejecutando un método o siendo inicializada en `__init__`. Sirve para que cada objeto acceda y modifique sus propios atributos internos (como `self.saldo` o `self.edad`) sin confundirlos con variables locales ni alterar los datos de otros objetos de la misma clase.

## Un error que detecté y cómo lo corregí

* **Error:** Al escribir métodos dentro de las clases, olvidé incluir `self` como primer parámetro de la función (por ejemplo, `def consultar_saldo():`) o intenté acceder a un atributo escribiendo `saldo` en lugar de `self.saldo`, lo que generó un `TypeError` o un `NameError` al ejecutar.
* **Corrección:** Agregué `self` como primer parámetro en la firma de todos los métodos de instancia y antepuse `self.` cada vez que necesitaba leer o modificar un atributo propio del objeto.

*(Nota: Si tuviste algún otro error específico al programar o ejecutar en tu computadora, puedes reemplazar este ejemplo por el tuyo).*

## Dudas para el jueves