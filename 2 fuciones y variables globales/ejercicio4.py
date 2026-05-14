print('biencenido al programa para converir unidades')

def convertir_distancia(metros):
    centimetros = metros * 100
    kilometros = metros / 1000
    return centimetros, kilometros

def convertir_peso(kilos):
    gramos = kilos * 1000
    libras = kilos * 2.20462
    return gramos, libras

def convertir_tiempo(horas):
    minutos = horas * 60
    segundos = horas * 3600
    return minutos, segundos

opcion = 0

while opcion != 4:
    print('convertidor de unidades.')
    print('1. Convertir Metros (a centimetros y kilometros).')
    print('2. Convertir Kilos (a gramos y libras).')
    print('3. Convertir Horas (a minutos y segundos).')
    print('4. Salir.')
    
    opcion = int(input('Seleccione una opcion: '))

    if opcion == 1:
        valor = float(input('Ingrese la cantidad de metros: '))
        centimetros, kilometros = convertir_distancia(valor)
        print(f'Resultado: {valor} metros son {centimetros} cm y {kilometros} km.')

    elif opcion == 2:
        valor = float(input('Ingrese la cantidad de kilos: '))
        gramos, libras = convertir_peso(valor)
        print(f'Resultado: {valor} kilos son {gramos} gramos y {libras:.2f} libras.')

    elif opcion == 3:
        valor = float(input('Ingrese la cantidad de horas: '))
        minutos, segundos = convertir_tiempo(valor)
        print(f'Resultado: {valor} horas son {minutos} minutos y {segundos} segundos.')

    elif opcion == 4:
        print('Finalizando programa.')

    else:
        print('Opcion no valida, intente de nuevo.')