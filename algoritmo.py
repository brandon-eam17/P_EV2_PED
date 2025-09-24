import time

# Algoritmo Fuerza Bruta
def sum_cuadrados_iter(n):
    suma = 0
    for i in range(1, n + 1):
        suma += i**2
    return suma

# Algoritmo Optimo
def sum_cuadrados_form(n):
    return n * (n + 1) * (2 * n + 1) // 6

n = 10_000_000

# Resualtado de Fuerza Bruta
inicio = time.time()
resultado_iter = sum_cuadrados_iter(n)
fin = time.time()
print(f"Suma iterativa: {resultado_iter}")
print(f"Tiempo iterativo: {fin - inicio:.6f} sefundos")

# Resultado Optimo
inicio = time.time()
resultado_form = sum_cuadrados_form(n)
fin = time.time()
print(f"Suma con formula: {resultado_form}")
print(f"Tiempo con formula: {fin - inicio:.6f} sefundos")
