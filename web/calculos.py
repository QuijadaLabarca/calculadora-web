def calcular(numero1, numero2, operacion):

    if operacion == "Suma":
        return numero1 + numero2

    elif operacion == "Resta":
        return numero1 - numero2

    elif operacion == "Multiplicación":
        return numero1 * numero2

    elif operacion == "División":
        if numero2 == 0:
            return "Error: división por cero"
        return numero1 / numero2

    return "Operación no válida"
