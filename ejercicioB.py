# Autor: Josmany Alvarez
# Fecha: 16/06/2026
# b) Desarrolla un sistema de venta de entradas para un cine.
# El programa debe pedir la edad del cliente y si posee una tarjeta
# de membresía estudiantil (Sí/No). La tarifa normal es de $8.00.
# Si es menor de 12 años, paga $4.00. Si tiene entre 12 y 18 años
# y es estudiante, recibe un 20% de descuento sobre la tarifa normal.
# Si tiene más de 60 años, paga $5.00. Calcula y muestra el precio final.

edad = int(input("Ingrese su edad: "))
estudiante = input("¿Tiene tarjeta estudiantil? (Si/No): ").lower()

precio = 8.00

if edad < 12:
    precio = 4.00
elif 12 <= edad <= 18 and estudiante == "si":
    precio = precio * 0.80
elif edad > 60:
    precio = 5.00

print("Precio final: $", precio)