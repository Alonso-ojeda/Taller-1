print('bienvenidos al programa para calcular propina: ')

cuenta = float(input('indica el valor de la cuenta: '))

cantidad_propina = int(input('indica el valor de la propina, 10%, 15%, 20%: '))

valor_propina = (cuenta/100)*cantidad_propina

total = valor_propina + cuenta

print(f'el valor de la cueta es: {total}')
print(f'valor de cuenta: {cuenta} + {valor_propina} total: {total}')