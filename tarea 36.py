saldo = 100000

print("1. Consultar saldo")
print("2. Depositar")
print("3. Retirar")

opcion = int(input("Seleccione una opción: "))

if opcion == 1:
    print("Saldo actual:", saldo)

elif opcion == 2:
    monto = float(input("Monto a depositar: "))
    saldo += monto
    print("Nuevo saldo:", saldo)

elif opcion == 3:
    monto = float(input("Monto a retirar: "))
    if monto <= saldo:
        saldo -= monto
        print("Nuevo saldo:", saldo)
    else:
        print("Fondos insuficientes")

else:
    print("Opción inválida")