# Autor: Josmany Alvarez
# Fecha: 16/06/2026

# c) Solicita al usuario las longitudes de tres lados de un triángulo.
# Primero, verifica si con esas medidas se puede formar un triángulo
# (la suma de dos lados cualesquiera siempre debe ser mayor que el tercero).
# Si es válido, clasifícalo en "Equilátero" (3 lados iguales),
# "Isósceles" (2 iguales) o "Escaleno" (todos diferentes).

lado1 = float(input("Ingrese el lado 1: "))
lado2 = float(input("Ingrese el lado 2: "))
lado3 = float(input("Ingrese el lado 3: "))

if (lado1 + lado2 > lado3) and (lado1 + lado3 > lado2) and (lado2 + lado3 > lado1):

    if lado1 == lado2 == lado3:
        print("Triángulo Equilátero")
    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print("Triángulo Isósceles")
    else:
        print("Triángulo Escaleno")

else:
    print("No se puede formar un triángulo")