# Datos de las cuentas
while True:
    try:
        saldo1 = float(input("Escribe el saldo inicial de la Cuenta 1: "))
        break
    except ValueError:
        print("Valor inválido. Ingrese un número.")

while True:
    try:
        saldo2 = float(input("Escribe el saldo inicial de la Cuenta 2: "))
        break
    except ValueError:
        print("Valor inválido. Ingrese un número.")

cuenta_activa = None
op = 0

while op != 5:
    if cuenta_activa is None:
        print("\n--- SELECCIONAR CUENTA ---")
        print("1. Cuenta 1")
        print("2. Cuenta 2")
        print("5. Salir")
        try:
            op = int(input("Seleccione una cuenta: "))
        except ValueError:
            print("Opción inválida. Ingrese un número.")
            continue
        if op == 1:
            cuenta_activa = 1
            print("\nBienvenido a Cuenta 1")
        elif op == 2:
            cuenta_activa = 2
            print("\nBienvenido a Cuenta 2")
        elif op == 5:
            print("Gracias por usar el sistema bancario.")
        else:
            print("Opción inválida.")
    else:
        nombre = f"Cuenta {cuenta_activa}"
        print(f"\n--- MENÚ ({nombre}) ---")
        print("1. Consultar saldo")
        print("2. Depositar dinero")
        print("3. Retirar dinero")
        print("4. Cambiar de cuenta")
        print("5. Salir")
        try:
            op = int(input("Seleccione una opción: "))
        except ValueError:
            print("Opción inválida. Ingrese un número.")
            continue

        if op == 1:
            saldo = saldo1 if cuenta_activa == 1 else saldo2
            print(f"Saldo actual: ${saldo:.2f}")

        elif op == 2:
            try:
                deposito = float(input("Ingrese monto a depositar: "))
            except ValueError:
                print("Valor inválido. Ingrese un número.")
                continue
            if deposito > 0:
                if cuenta_activa == 1:
                    saldo1 += deposito
                    print(f"Depósito exitoso. Nuevo saldo: ${saldo1:.2f}")
                else:
                    saldo2 += deposito
                    print(f"Depósito exitoso. Nuevo saldo: ${saldo2:.2f}")
            else:
                print("Monto de depósito inválido.")

        elif op == 3:
            try:
                retiro = float(input("Ingrese monto a retirar: "))
            except ValueError:
                print("Valor inválido. Ingrese un número.")
                continue
            saldo = saldo1 if cuenta_activa == 1 else saldo2
            saldo_otra = saldo2 if cuenta_activa == 1 else saldo1
            impuesto = retiro * 0.004
            total = retiro + impuesto

            if retiro <= 0:
                print("Monto de retiro inválido.")
            elif abs(retiro - saldo) < 0.001:
                if impuesto > saldo_otra:
                    otra = "Cuenta 2" if cuenta_activa == 1 else "Cuenta 1"
                    print(f"La {otra} no tiene saldo suficiente para cubrir el impuesto 4x1000 (${impuesto:.2f}).")
                else:
                    if cuenta_activa == 1:
                        saldo1 = 0
                        saldo2 -= impuesto
                    else:
                        saldo2 = 0
                        saldo1 -= impuesto
                    otra = "Cuenta 2" if cuenta_activa == 1 else "Cuenta 1"
                    saldo_actual = saldo1 if cuenta_activa == 1 else saldo2
                    saldo_otra_actual = saldo2 if cuenta_activa == 1 else saldo1
                    print(f"Retiro total de {nombre}.")
                    print(f"Retiro:           ${retiro:.2f}")
                    print(f"Impuesto 4x1000:  ${impuesto:.2f} (cobrado a {otra})")
                    print(f"Nuevo saldo {nombre}: ${saldo_actual:.2f}")
                    print(f"Nuevo saldo {otra}: ${saldo_otra_actual:.2f}")
            elif total > saldo:
                print("Saldo insuficiente (incluyendo impuesto 4x1000).")
            else:
                if cuenta_activa == 1:
                    saldo1 -= total
                    print(f"Retiro:           ${retiro:.2f}")
                    print(f"Impuesto 4x1000:  ${impuesto:.2f}")
                    print(f"Total descontado: ${total:.2f}")
                    print(f"Nuevo saldo:      ${saldo1:.2f}")
                else:
                    saldo2 -= total
                    print(f"Retiro:           ${retiro:.2f}")
                    print(f"Impuesto 4x1000:  ${impuesto:.2f}")
                    print(f"Total descontado: ${total:.2f}")
                    print(f"Nuevo saldo:      ${saldo2:.2f}")

        elif op == 4:
            cuenta_activa = None

        elif op == 5:
            print("Gracias por usar el sistema bancario.")

        else:
            print("Opción inválida.")