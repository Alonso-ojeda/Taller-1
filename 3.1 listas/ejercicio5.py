print('bienvenido al simulador de playlist musical')

import random

lista_reproduccion = []
indice_actual = 0

def agregar_cancion(titulo, artista, duracion):
    global lista_reproduccion
    nueva_cancion = {
        'titulo': titulo,
        'artista': artista,
        'duracion': duracion
    }
    lista_reproduccion.append(nueva_cancion)
    print('Cancion agregada a la lista')

def reproducir_actual():
    global lista_reproduccion, indice_actual
    if not lista_reproduccion:
        print('La lista esta vacia')
        return
    cancion = lista_reproduccion[indice_actual]
    print(f'Reproduciendo: {cancion["titulo"]} de {cancion["artista"]}')

def siguiente_cancion():
    global lista_reproduccion, indice_actual
    if not lista_reproduccion:
        return
    if indice_actual < len(lista_reproduccion) - 1:
        indice_actual = indice_actual + 1
    else:
        indice_actual = 0
    reproducir_actual()

def anterior_cancion():
    global lista_reproduccion, indice_actual
    if not lista_reproduccion:
        return
    if indice_actual > 0:
        indice_actual = indice_actual - 1
    else:
        indice_actual = len(lista_reproduccion) - 1
    reproducir_actual()

def modo_aleatorio():
    global lista_reproduccion, indice_actual
    if len(lista_reproduccion) > 1:
        random.shuffle(lista_reproduccion)
        indice_actual = 0
        print('Lista mezclada aleatoriamente')
        reproducir_actual()

def buscar_cancion(termino):
    for cancion in lista_reproduccion:
        if termino.lower() in cancion['titulo'].lower():
            print(f'Encontrada: {cancion["titulo"]} - {cancion["artista"]} ({cancion["duracion"]} seg)')
            return
    print('No se encontro la cancion')

def calcular_duracion_total():

    total = 0
    for cancion in lista_reproduccion:
        total = total + cancion['duracion']

    minutos = total // 60
    segundos = total % 60
    print(f'Duracion total de la lista: {minutos} minutos y {segundos} segundos')

opcion = 0
while opcion != 7:

    print('SIMULADOR DE PLAYLIST')
    print('1. Agregar cancion')
    print('2. Reproducir siguiente')
    print('3. Reproducir anterior')
    print('4. Modo aleatorio')
    print('5. Buscar cancion')
    print('6. Ver duracion total')
    print('7. Salir')
    
    opcion = int(input('Seleccione una opcion: '))

    if opcion == 1:
        titulo = input('Titulo de la cancion: ')
        artista = input('Artista: ')
        duracion = int(input('Duracion en segundos: '))
        agregar_cancion(titulo, artista, duracion)
    elif opcion == 2:
        siguiente_cancion()
    elif opcion == 3:
        anterior_cancion()
    elif opcion == 4:
        modo_aleatorio()
    elif opcion == 5:
        termino = input('Nombre de la cancion a buscar: ')
        buscar_cancion(termino)
    elif opcion == 6:
        calcular_duracion_total()
    elif opcion == 7:
        print('Apagando reproductor')