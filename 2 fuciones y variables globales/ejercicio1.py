print('bienvenido al programa para calcular el area.')

opcion = 0

while opcion != 4:
    print('1. calcular area de un cudrado')

    print('2. calcular area de un rectangulo')

    print('3. calcular area de un triangulo')

    print('4. calcular area de circulo')

    print('5. salir')

    opcion = int(input('seleccione la figura a la que quieres sacar el area: '))

    if opcion == 1:
        n1 = float(input('ingrese el valor de uno de los lados del cuadrado: '))
        print(f'el area del cuadrado es: {n1**2}')

    elif opcion == 2:
        n1 = float(input('ingrese la medida de la base del rectangulo: '))
        n2 = float(input('ingrese la medida de la altura del rectangulo: '))
        print(f'el area del rectangulo es: {n1*n2}')
    
    elif opcion == 3:
        n1 = float(input('ingrese la medida de la base del tiangulo: '))
        n2 = float(input('ingrese la medida de la altura del truangulo: '))
        print(f'el area del triagulo es: {(n1*n2)/2}')
    
    elif opcion == 4:
        n1 = float(input('ingrese la medida del radio del circulo: '))
        print(f'el area del circulo es: {n1*3.14159:.2f}')

    elif opcion == 5:
        print('haz desidido salir del programa que tenga feliz dia')

    else:
        print('seleccion invalida intente nuevamente')
