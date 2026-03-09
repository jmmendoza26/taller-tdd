from funciones.factorial import factorial

resultado = factorial(5)
print(f"factorial(5) -> {resultado}")
assert resultado == 120, "Error: 5! debería ser 120"

resultado = factorial(0)
print(f"factorial(0) -> {resultado}")
assert resultado == 1, "Error: 0! debería ser 1"