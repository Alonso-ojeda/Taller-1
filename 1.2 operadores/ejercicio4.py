print('bienvenidos al programa para crear una contraseña')

intentos = 0

contraseña_usurio = ''

while contraseña_usurio != 'python123':

    contraseña_usurio = input('ingresa la contraseña: ')
    
    intentos = intentos + 1

    if contraseña_usurio != 'python123':
        print('contraseña incorrecta, intenta de nuevo. ')

print(f'aceeso consedido. realizaste {intentos} intentos. ')