# Autor: Josmany Alvarez
# Fecha: 16/06/2026

# g) Escribe un algoritmo que permita al profesor ingresar las notas
# finales de sus estudiantes una por una. Para finalizar la entrada
# de notas finales, el profesor debe escribir -1.
# Durante la captura, si se introduce una nota inválida
# (menor que 0 o mayor que 50), el programa debe ignorar ese número,
# mostrar una alerta y continuar pidiendo la siguiente nota sin
# interrumpir el proceso. Al terminar, calcula la sumatoria y el
# promedio general de las notas válidas.

suma = 0
cantidad = 0

while True:

    nota = float(input("Ingrese una nota (-1 para finalizar): "))

    if nota == -1:
        break

    if nota < 0 or nota > 50:
        print("Alerta: nota inválida.")
        continue

    suma += nota
    cantidad += 1

if cantidad > 0:
    promedio = suma / cantidad
    print("Sumatoria de notas:", suma)
    print("Promedio general:", promedio)
else:
    print("No se ingresaron notas válidas.")