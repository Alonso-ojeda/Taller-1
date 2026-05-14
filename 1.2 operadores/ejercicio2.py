print('bienvenido al programa de calcular descuentos.')

monto = float(input('ingresa el monto para aplicar el descuento repctivo: '))

if monto >= 100000:
    descunto = monto*.15
    total = monto - descunto
    print(f'su descuento es del 15% el valor total es: {total:.2f}')
elif monto >= 50000 and monto <= 100000:
    descunto = monto*.10
    total = monto - descunto
    print(f'su descuuento es del 10% el valor total es: {total:.2f}')
elif monto >= 20000 and monto <= 50000:
    descunto = monto*.05
    total = monto - descunto
    print(f'su descuento es del 5% el valor total es: {total:.2f}')
else:
    print('su monto no tiene descuento gracias por la compra')