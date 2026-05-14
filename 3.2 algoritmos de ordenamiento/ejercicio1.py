print('bienvenido a el programa que compara algoritmos.')


import time
import random

def ordenamiento_burbuja(lista):

    n = len(lista)
    for i in range(n - 1):
        intercambios = False
        for j in range(n - 1 - i):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                intercambios = True
        if not intercambios:
            break
    return lista

def ordenamiento_seleccion(lista):

    n = len(lista)
    for i in range(n - 1):
        indice_minimo = i
        for j in range(i + 1, n):
            if lista[j] < lista[indice_minimo]:
                indice_minimo = j
        if indice_minimo != i:
            lista[i], lista[indice_minimo] = lista[indice_minimo], lista[i]
    return lista

def ordenamiento_insercion(lista):
    
    for i in range(1, len(lista)):
        elemento_actual = lista[i]
        posicion = i

        while posicion > 0 and lista[posicion - 1] > elemento_actual:
            lista[posicion] = lista[posicion - 1]
            posicion = posicion - 1
        lista[posicion] = elemento_actual

    return lista

def comparar_algoritmos_clase(tamaño):

    numeros_base = [random.randint(1, 1000) for _ in range(tamaño)]
    print(f'Prueba con {tamaño} elementos')

    lista_burbuja = numeros_base.copy()
    inicio = time.time()
    ordenamiento_burbuja(lista_burbuja)
    tiempo_burbuja = time.time() - inicio
    print(f'Burbuja: {tiempo_burbuja:.6f} segundos')

    lista_seleccion = numeros_base.copy()
    inicio = time.time()
    ordenamiento_seleccion(lista_seleccion)
    tiempo_seleccion = time.time() - inicio
    print(f'Seleccion: {tiempo_seleccion:.6f} segundos')

    lista_insercion = numeros_base.copy()
    inicio = time.time()
    ordenamiento_insercion(lista_insercion)
    tiempo_insercion = time.time() - inicio
    print(f'Insercion: {tiempo_insercion:.6f} segundos')

cantidad = int(input('Ingrese el tamano de la lista: '))
comparar_algoritmos_clase(cantidad)