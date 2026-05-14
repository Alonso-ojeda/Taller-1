print('bienvenidos al programa para calcular el indide de masa corporal')

peso = float(input('indicame el peso a calcular en kilos: '))

altura = float(input('indicame la altura a calcular en metros: '))
calculo = peso/(altura**2)
Imc = calculo

print(f'su indice de masa corporal es {calculo:.2f}')
if Imc < 18.5:
    print('peso bajo')
elif Imc >= 18.5 and Imc < 25:
    print('peso normal')
elif Imc >= 25 and Imc < 30:
    print('sobre peso')
else:
    print('obesidad')