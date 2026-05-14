print('bienvenido al programa para manejar inventario,')

productos_disponibles = 100


def vender_producto(cantidad):
    global productos_disponibles
    if cantidad <= productos_disponibles:
        productos_disponibles = productos_disponibles - cantidad
        print(f'Venta realizada: {cantidad} unidades.')
    else:
        print('Error: No hay suficiente inventario para realizar esta venta.')

def reabastecer(cantidad):
    global productos_disponibles
    productos_disponibles = productos_disponibles + cantidad
    print(f'Inventario actualizado: se han añadido {cantidad} unidades.')

def consultar_inventario():
    return productos_disponibles

def inventario_bajo():
    if productos_disponibles < 10:
        return True
    else:
        return False

def reporte_inventario():
    print('REPORTE DE INVENTARIO')
    print(f'Existencias totales: {productos_disponibles}')
    
    if inventario_bajo():
        print('Estado: ALERTA - INVENTARIO BAJO')
    else:
        print('Estado: Existencias suficientes')

opcion = 0

while opcion != 5:
    print('GESTION DE INVENTARIO.')
    print('1. Vender producto.')
    print('2. Reabastecer inventario.')
    print('3. Consultar disponibilidad.')
    print('4. Ver reporte completo.')
    print('5. Salir.')
    
    opcion = int(input('Seleccione una opcion: '))

    if opcion == 1:
        cantidad_venta = int(input('Ingrese la cantidad a vender: '))
        vender_producto(cantidad_venta)

    elif opcion == 2:
        cantidad_carga = int(input('Ingrese la cantidad para reabastecer: '))
        reabastecer(cantidad_carga)

    elif opcion == 3:
        total = consultar_inventario()
        print(f'Cantidad disponible actualmente: {total}.')

    elif opcion == 4:
        reporte_inventario()

    elif opcion == 5:
        print('Cerrando el sistema de inventario.')

    else:
        print('Opcion no valida, intente de nuevo.')