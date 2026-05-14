print('beinvenidos al programa para simular una compra de una tienda')

producto = str(input('indicame el nombre del producto: '))

precio_und = int(input('indicame el precio unitario del producto: '))

cantidad = int(input('indicame la cantidad de unidades que deseas comprar: '))

subtotal = float(precio_und * cantidad)

iva =float(subtotal * .19)

total = float(subtotal + iva)

print(f'Producto: {producto}. Unidades: {cantidad}.  Valor unitario: {precio_und}.  Iva: {iva}.  Total: {total}. ')