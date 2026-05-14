print('bienvenido al programa para sumar, restar, multiplicar y dividir.')

opcion = 0 

while opcion != 4:

    print('1. sumar')

    print('2. restar')

    print('3. multiplicar')

    print('4. salir')

    opcion = int(input('seleccione la operacion que deseas realizar: '))

    if opcion == 1:
        n1 = float(input('ingresa el primer dato: '))
        n2 = float(input('ingresa el segundo dato: '))
        print(f'resultado de la suma {n1+n2}')

    elif opcion == 2:
        n1 = float(input('ingresa el primer dato: '))
        n2 = float(input('ingresa el segundo dato: '))
        print(f'resultado de la resta {n1-n2}')

    elif opcion == 3:
        n1 = float(input('ingresa el primer dato: '))
        n2 = float(input('ingresa el segundo dato: '))
        print(f'resultado de la multipliaca {n1*n2}')

    elif opcion == 4:
        print('haz desidido salir del programa que tenga feliz dia.')

    else:
        print('seleccion invalida intente de nuevo')