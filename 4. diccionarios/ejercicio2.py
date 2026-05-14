print('bienvenido al programa de tienda virtual')

catalogo = {
    'laptop': {'precio': 1500, 'categoria': 'electronica', 'stock': 10},
    'teclado': {'precio': 50, 'categoria': 'accesorios', 'stock': 20},
    'monitor': {'precio': 300, 'categoria': 'electronica', 'stock': 5}
}
carrito = {}

def agregar_al_carrito(nombre_producto, cantidad):
    global catalogo, carrito
    nombre = nombre_producto.lower()
    
    if nombre in catalogo:
        if catalogo[nombre]['stock'] >= cantidad:

            catalogo[nombre]['stock'] -= cantidad
            
            if nombre in carrito:
                carrito[nombre] += cantidad
            else:
                carrito[nombre] = cantidad
            print('Producto añadido al carrito')
        else:
            print('Stock insuficiente')
    else:
        print('Producto no existe en el catalogo')

def calcular_total():
    subtotal = 0
    for nombre, cantidad in carrito.items():
        precio_unitario = catalogo[nombre]['precio']
        subtotal += precio_unitario * cantidad
    
    descuento = 0
    if subtotal > 1000:
        descuento = subtotal * 0.10
        print('Se aplico un descuento del 10% por compra mayor a 1000')
    
    total_final = subtotal - descuento
    return subtotal, descuento, total_final

def mostrar_inventario():
    print('ESTADO DEL INVENTARIO')
    for nombre, info in catalogo.items():
        print(f'Producto: {nombre} | Stock: {info["stock"]} | Precio: {info["precio"]}')

def mostrar_carrito():
    if not carrito:
        print('El carrito esta vacio')
        return
    print('CONTENIDO DEL CARRITO')
    for nombre, cantidad in carrito.items():
        print(f'Item: {nombre} | Cantidad: {cantidad}')

opcion = 0
while opcion != 5:
    print('TIENDA VIRTUAL E-COMMERCE')
    print('1. Ver catalogo e inventario')
    print('2. Agregar producto al carrito')
    print('3. Ver carrito')
    print('4. Finalizar compra (Total y Descuentos)')
    print('5. Salir')
    
    opcion = int(input('Seleccione una opcion: '))

    if opcion == 1:
        mostrar_inventario()

    elif opcion == 2:
        prod = input('Nombre del producto: ')
        cant = int(input('Cantidad: '))
        agregar_al_carrito(prod, cant)

    elif opcion == 3:
        mostrar_carrito()

    elif opcion == 4:
        sub, desc, tot = calcular_total()
        print(f'Subtotal: {sub}')
        print(f'Descuento: {desc}')
        print(f'Total a pagar: {tot}')
        
        carrito = {}
        
    elif opcion == 5:
        print('Gracias por su visita')