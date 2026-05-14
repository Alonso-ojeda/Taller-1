import random

numero_secreto = random.randint(1, 100)
intentos = 0
adivinado = False


def generar_numero():

    return 50

def verificar_adivinanza(numero_usuario, numero_objetivo):
    if numero_usuario < numero_objetivo:
        print('Demasiado bajo Intenta con un número mas grande.')
        return False
    elif numero_usuario > numero_objetivo:
        print('Demasiado alto Intenta con un número mas pequeño.')
        return False
    else:
        print('Felicidades Has adivinado el número.')
        return True

def aumentar_intentos():
    global intentos
    intentos = intentos + 1

def mostrar_estadisticas():
    print('\n' + '='*25)
    print('resumen del juego')
    print('='*25)
    print(f'Número secreto: {numero_secreto}')
    print(f'Total de intentos: {intentos}')
    print('='*25)


print('Bienvenido al juego de adivinanza')
print('He pensado un número entre 1 y 100. ¿Puedes adivinarlo?')

while adivinado == False:
    usuario_ingreso = int(input('\nIntroduce tu número: '))
    
    aumentar_intentos()
    
    adivinado = verificar_adivinanza(usuario_ingreso, numero_secreto)

mostrar_estadisticas()