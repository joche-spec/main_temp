def buscarMenor(lista):
    menor = lista[0]
    for elemento in lista:
        if elemento < menor:
            menor = elemento
        if elemento == 7:
            print("hola, soy el siete")
    return menor