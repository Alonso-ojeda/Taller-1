print('bienvenido el programa que calcula apartir de una lista')

def obtener_promedio(numeros):
    if not numeros:
        return 0
    return sum(numeros) / len(numeros)

def obtener_mediana(numeros):
    if not numeros:
        return 0
    lista_ordenada = sorted(numeros)
    n = len(lista_ordenada)
    mitad = n // 2
    
    if n % 2 == 0:

        return (lista_ordenada[mitad - 1] + lista_ordenada[mitad]) / 2
    
    else:

        return lista_ordenada[mitad]

def obtener_moda(numeros):
    if not numeros:
        return None
    frecuencias = obtener_frecuencias(numeros)
    maxima_frecuencia = max(frecuencias.values())
    
    modas = [num for num, frecuencia in frecuencias.items() if frecuencia == maxima_frecuencia]
    return modas

def obtener_frecuencias(numeros):
    frecuencias = {}
    for num in numeros:
        if num in frecuencias:
            frecuencias[num] += 1
        else:
            frecuencias[num] = 1
    return frecuencias

def analizar_comparativa_promedio(numeros, promedio):
    mayores = [num for num in numeros if num > promedio]
    menores = [num for num in numeros if num < promedio]
    return mayores, menores

def obtener_rango(numeros):
    if not numeros:
        return 0
    return max(numeros) - min(numeros)

print('CALCULADORA DE ESTADISTICA')

entrada = input('Ingrese los numeros separados por espacios: ')
lista_numeros = [float(x) for x in entrada.split()]

if not lista_numeros:
    print('No se ingresaron datos.')
else:

    promedio = obtener_promedio(lista_numeros)
    mediana = obtener_mediana(lista_numeros)
    moda = obtener_moda(lista_numeros)
    rango = obtener_rango(lista_numeros)
    
    mayores_prom, menores_prom = analizar_comparativa_promedio(lista_numeros, promedio)
    frecuencias = obtener_frecuencias(lista_numeros)

    print('REPORTE ESTADISTICO')
    print(f'Lista original: {lista_numeros}')
    print(f'Promedio: {promedio:.2f}')
    print(f'Mediana: {mediana}')
    print(f'Moda: {moda}')
    print(f'Rango (Max - Min): {rango}')
    print(f'Numeros mayores al promedio: {mayores_prom}')
    print(f'Numeros menores al promedio: {menores_prom}')
    print('Frecuencia de cada numero:')
    for num, veces in frecuencias.items():
        print(f' Numero {num}: se repite {veces} veces')