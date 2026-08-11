def contar_temperatura(lista, temp):
    repeticion = 0
    for temperatura in lista:
        if temp == temperatura:
            repeticion += 1
    return repeticion