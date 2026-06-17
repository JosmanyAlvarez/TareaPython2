# Autor: Josmany Alvarez
# Fecha: 16/06/2026

# h) Solicita al usuario un número entero que representará la altura
# de una figura. El programa debe imprimir en la consola un triángulo
# rectángulo hecho de asteriscos (*). Por ejemplo, si el usuario
# ingresa 4, la salida debe ser:
#
# *
# **
# ***
# ****

altura = int(input("Ingrese la altura del triángulo: "))

for i in range(1, altura + 1):
    print("*" * i)