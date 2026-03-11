numero = int(input("Ingrese un número entero: "))
def numero_a_letras(numero):
    unidades = ["", "uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve"]
    especiales = ["diez", "once", "doce", "trece", "catorce", "quince"]
    decenas = ["", "", "veinte", "treinta", "cuarenta", "cincuenta",
               "sesenta", "setenta", "ochenta", "noventa"]
    centenas = ["", "ciento", "doscientos", "trescientos", "cuatrocientos",
                "quinientos", "seiscientos", "setecientos", "ochocientos", "novecientos"]

    if numero == 0:
        return "cero"
    elif numero == 100:
        return "cien"
    elif numero < 10:
        return unidades[numero]
    elif numero < 16:
        return especiales[numero - 10]
    elif numero < 20:
        return "dieci" + unidades[numero - 10]
    elif numero < 30:
        if numero == 20:
            return "veinte"
        return "veinti" + unidades[numero - 20]
    elif numero < 100:
        if numero % 10 == 0:
            return decenas[numero // 10]
        return decenas[numero // 10] + " y " + unidades[numero % 10]
    elif numero < 1000:
        if numero % 100 == 0:
            return centenas[numero // 100]
        return centenas[numero // 100] + " " + numero_a_letras(numero % 100)
    else:
        return "Número fuera de rango"
    
resultado = numero_a_letras(numero)
print("Resultado:", resultado)