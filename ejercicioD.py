# Autor: Josmany Alvarez
# Fecha: 16/06/2026

# d) Contador de Vocales. Pide al usuario que introduzca una frase
# o palabra. Utilizando un WHILE, recorre el texto y cuenta cuántas
# vocales que contiene en total, sin importar si están en mayúsculas
# o minúsculas.

texto = input("Ingrese una frase o palabra: ")

contador = 0
i = 0

while i < len(texto):
    if texto[i].lower() in "aeiou":
        contador += 1
    i += 1

print("Cantidad de vocales:", contador)