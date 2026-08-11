def ordenar_temperatura(lista):
    for i in range(1, len(lista)):
        for j in range(0, len(lista)-1):
            if lista[j] > lista[j + 1]:
                aux = lista[j]
                lista[j] = lista[i]
                lista[j + 1] = aux