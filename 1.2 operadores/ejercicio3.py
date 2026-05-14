print('bienvenido al programa para calcular cuantos pares hay en un rango asignado.')

rango = int(input('indicame el numero que quieres saber cuantos pares hay: '))
contador = 0
for i in range(1, rango+1):
    if i % 2 == 0:
        contador = contador + 1

print(f'hay {contador} numeros pares.')