from ej7 import agregar_temperatura
from ej2 import buscarMayor
from ej3 import buscarMenor
from ej1 import calcular_promedio
from ej5 import contar_temperatura
from ej4 import ver_temperatura
from ej6 import ordenar_temperatura

repeticion = 0
lista = []
temperaturas = []
while True :
    print("agregar temperatura(1) \nver temperatura(2) \ncalcular promedio(3) \nbuscar mayor(4) \nbuscar menor(5) \ncontar temperatura(6) \nordenar temperatura(7) \n salir(8)")
    eleccion = int(input())
    if eleccion == 1:
        temp = int(input("ingresa una temperatura: "))
        temperaturas.append(temp)
    elif eleccion == 2:
        print(temperaturas)
    elif eleccion == 3:
        promedio =  calcular_promedio(temperaturas)
        print(promedio)
    elif eleccion == 4:
        mayor = buscarMayor(temperaturas)
        print(mayor)
    elif eleccion == 5:
        menor = buscarMenor(temperaturas)
        print(menor)
    elif eleccion == 6:
        temp = int(input("Ingrese la temperatura a contar: "))
        cont = contar_temperatura(temperaturas, temp)
        print(cont)
    elif eleccion == 7:
        print(temperaturas)
        for i in range(1, len(temperaturas)):
            for j in range(0, len(temperaturas)-1):
                if temperaturas[j] > temperaturas[j + 1]:
                    aux = temperaturas[j]
                    temperaturas[j] = temperaturas[i]
                    temperaturas[j + 1] = aux
    else :
        eleccion == 8
        print("chau")