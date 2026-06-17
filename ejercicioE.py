# Autor: Josmany Alvarez
# Fecha: 16/06/2026

# e) Desarrolla un programa que pide un número que indica el límite
# superior N. Utilizando un bucle for, calcula la suma de todos los
# números impares que se encuentran en el rango desde 1 hasta N.
# Al final, muestra la cantidad de números procesados, y el resultado
# de la sumatoria.

N = int(input("Ingrese el límite superior N: "))

suma = 0
cantidad = 0

for i in range(1, N + 1):
    if i % 2 != 0:
        suma += i
        cantidad += 1

print("Cantidad de números procesados:", cantidad)
print("Resultado de la sumatoria:", suma)