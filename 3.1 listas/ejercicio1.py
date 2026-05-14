print('bienvenido al programa de sistema de inventario')

inventario = []

def agregar_producto(nombre, cantidad):
    global inventario
    producto = {'nombre': nombre, 'cantidad': cantidad}
    inventario.append(producto)
    print('Producto registrado correctamente.')

def buscar_producto(nombre_buscar):
    for producto in inventario:
        if producto['nombre'].lower() == nombre_buscar.lower():
            return producto
    return None

def actualizar_cantidad(nombre_producto, nueva_cantidad):
    producto = buscar_producto(nombre_producto)
    if producto:
        producto['cantidad'] = nueva_cantidad
        print('Cantidad actualizada con exito.')
    else:
        print('Error: El producto no existe en el inventario.')

def mostrar_inventario_completo():
    print('INVENTARIO COMPLETO')
    if not inventario:
        print('El inventario esta vacio.')
    else:
        for producto in inventario:
            print(f'Producto: {producto['nombre']} | Cantidad: {producto['cantidad']}')
    print('-------------------------------------------')

def mostrar_stock_bajo():
    print('productos con stok bajo. (< 5)')
    hay_stock_bajo = False
    for producto in inventario:
        if producto['cantidad'] < 5:
            print(f'ALERTA: {producto['nombre']} tiene solo {producto['cantidad']} unidades.')
            hay_stock_bajo = True
    
    if not hay_stock_bajo:
        print('No hay productos con existencias criticas.')

opcion = 0
while opcion != 6:
    print('\nSISTEMA DE TIENDA')
    print('1. Agregar producto')
    print('2. Buscar producto')
    print('3. Actualizar cantidad')
    print('4. Ver inventario completo')
    print('5. Ver productos con stock bajo')
    print('6. Salir')
    
    opcion = int(input('\nSeleccione una opcion: '))

    if opcion == 1:
        nombre = input('Ingrese el nombre del producto: ')
        cantidad = int(input('Ingrese la cantidad inicial: '))
        agregar_producto(nombre, cantidad)

    elif opcion == 2:
        nombre = input('Ingrese el nombre del producto a buscar: ')
        resultado = buscar_producto(nombre)
        if resultado:
            print(f'Encontrado: {resultado['nombre']} tiene {resultado['cantidad']} unidades.')
        else:
            print('Producto no encontrado.')

    elif opcion == 3:
        nombre = input('Ingrese el nombre del producto a modificar: ')
        cantidad = int(input('Ingrese la nueva cantidad total: '))
        actualizar_cantidad(nombre, cantidad)

    elif opcion == 4:
        mostrar_inventario_completo()

    elif opcion == 5:
        mostrar_stock_bajo()

    elif opcion == 6:
        print('Saliendo del sistema de tienda.')

    else:
        print('Opcion invalida.')