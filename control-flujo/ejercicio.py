n1 = input('numero inicial ("cancelar para salir"): ')
if n1 == "cancelar":
    exit()

n1 = int(n1)

while True:
    n2 = input('siguiente numero ("cancelar para salir"): ')
    if n2 == "cancelar":
        break

    n2 = int(n2)
    operacion = input("selecciona operacion (sum, rest, mult, div): ")

    if operacion == "sum":
        n1 = n1 + n2
    elif operacion == "rest":
        n1 = n1 - n2
    elif operacion == "mult":
        n1 = n1 * n2
    elif operacion == "div":
        n1 = n1 / n2
    else:
        print("Operacion no valida")
        continue

    print(f"Resultado actual: {n1}")

    
       