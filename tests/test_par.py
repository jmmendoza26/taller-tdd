from funciones.es_par import es_par

resultado = es_par(4)
print(f"es_par(4) -> {resultado}")
assert resultado == True, "Error: 4 debería ser par"

resultado = es_par(7)
print(f"es_par(7) -> {resultado}")
assert resultado == False, "Error: 7 debería ser impar"

