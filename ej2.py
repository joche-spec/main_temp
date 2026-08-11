def buscarMayor(lista):
    mayor = lista[0]
    for elem in lista:
        if elem > mayor:
            mayor = elem
    return mayor