saldo = 5000
while True:
    print("1. Consultar saldo")
    print("2. Retirar dinero")
    print("3. Depositar dinero")
    print("4. salir")
    opcion = input("Seleccione una opción: ")
    if opcion == "1":
        print(f"Su saldo es: RD${saldo:.2f}")
    elif opcion == "2":
        monto = float(input("Ingrese el monto a retirar: "))
        if monto <= 0:
            print("El monto debe ser mayor a cero.")
        elif monto <= saldo:
            saldo -= monto
            print(f"Retiro exitoso. Su nuevo saldo es: RD${saldo:.2f}")
        else:
            print("Saldo insuficiente.")
    elif opcion == "3":
        monto = float(input("Ingrese el monto a depositar: "))
        if monto <= 0:
            print("El monto debe ser mayor a cero.")
        else:
            saldo += monto
            print(f"Depósito exitoso. Su nuevo saldo es: RD${saldo:.2f}")
    elif opcion == "4":
        print("Gracias por usar el cajero automático.")
        break
    else:
        print("Opción inválida. Por favor, seleccione una opción válida.")
