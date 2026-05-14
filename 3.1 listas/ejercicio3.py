print('bienvenido a este juego de adivinanzas de listas.')


import random

secuencia_secreta = []
intentos = 0

def generar_secuencia():

    global secuencia_secreta
    secuencia_secreta = []
    for i in range(5):
        secuencia_secreta.append(random.randint(1, 10))

def verificar_posiciones(secuencia_usuario):

    global secuencia_secreta
    aciertos = 0
    for i in range(5):

        if secuencia_usuario[i] == secuencia_secreta[i]:

            aciertos = aciertos + 1
    return aciertos

def obtener_entrada_usuario():

    print('Ingresa 5 numeros del 1 al 10 uno por uno:')
    entrada = []
    for i in range(5):

        numero = int(input(f'Numero {i+1}: '))
        entrada.append(numero)

    return entrada

generar_secuencia()
print('Bienvenido al juego de adivinanza de secuencia')
print('He guardado 5 numeros secretos entre el 1 y el 10')

adivinado = False
while adivinado == False:

    intentos = intentos + 1
    intento_usuario = obtener_entrada_usuario()
    correctos = verificar_posiciones(intento_usuario)
    
    if correctos == 5:
        print('Felicidades, has adivinado la secuencia completa')
        print(f'Total de intentos: {intentos}')
        adivinado = True
        
    else:
        print(f'Pista: Tienes {correctos} numeros en la posicion correcta')
        print('Sigue intentando')