def calcular_promedio(lista):
    total = 0
    contador = 0
    for elemento in lista:
        total += elemento
        contador += 1
    promedio = total / contador
    return promedio