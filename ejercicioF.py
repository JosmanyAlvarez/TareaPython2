# Autor: Josmany Alvarez
# Fecha: 16/06/2026

# f) Diseña un programa que simule un cajero automático básico mediante
# un menú en pantalla. Debe mostrar las opciones:
# 1. Consultar Saldo
# 2. Depositar Dinero
# 3. Retirar Dinero
# 4. Salir
# El programa debe repetirse continuamente usando un bucle WHILE hasta
# que el usuario digite la opción 4. Si ingresa un número inválido,
# debe avisar del error.

saldo = 100.00
opcion = 0

while opcion != 4:

    print("\n--- CAJERO AUTOMÁTICO ---")
    print("1. Consultar Saldo")
    print("2. Depositar Dinero")
    print("3. Retirar Dinero")
    print("4. Salir")

    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        print("Saldo actual: $", saldo)

    elif opcion == 2:
        deposito = float(input("Ingrese el monto a depositar: "))
        saldo += deposito
        print("Depósito realizado correctamente.")

    elif opcion == 3:
        retiro = float(input("Ingrese el monto a retirar: "))

        if retiro <= saldo:
            saldo -= retiro
            print("Retiro realizado correctamente.")
        else:
            print("Saldo insuficiente.")

    elif opcion == 4:
        print("Gracias por utilizar el cajero.")

    else:
        print("Error: opción inválida.")