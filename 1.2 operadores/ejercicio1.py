print('bienvenido al programa de clasificacion por edad')

edad = int(input('indica la edad de la persona para clasificar: '))

if edad > 0 and edad < 12:
    print('ninio')
elif edad >= 13 and edad <= 17:
    print('adolecente')
elif edad >= 18 and edad <= 64:
    print('adulto')
else:
    print('adulto mayor')
