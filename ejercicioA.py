# Autor: Josmany Alvarez
# Fecha: 16/06/2026
# a) Escribe un programa que solicite al usuario un número entero.
# El programa debe determinar e imprimir si el número es "Positivo",
# "Negativo" o "Cero". Además, si es diferente de cero, debe indicar
# si es "Par" o "Impar".

numero = int(input("Ingrese un número entero: "))

if numero > 0:
    print("Positivo")
elif numero < 0:
    print("Negativo")
else:
    print("Cero")

if numero != 0:
    if numero % 2 == 0:
        print("Par")
    else:
        print("Impar")