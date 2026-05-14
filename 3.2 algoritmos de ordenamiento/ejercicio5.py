print('bienvenido al programa que procesa texto')


def limpiar_palabra(palabra):
    
    return palabra.strip('.,;¡!¿?').lower()

def analizar_texto(texto_entrada):
    
    lista_palabras = texto_entrada.split()
    
    palabras_limpias = []
    for p in lista_palabras:
        palabras_limpias.append(limpiar_palabra(p))
    
    conjunto_unicas = set(palabras_limpias)
    
    total_palabras = len(palabras_limpias)
    cantidad_unicas = len(conjunto_unicas)
    
    return (total_palabras, cantidad_unicas, conjunto_unicas)

parrafo = input('Ingrese el texto a analizar: ')

if not parrafo:
    print('No se ingreso texto.')
else:

    total, unicas, palabras_set = analizar_texto(parrafo)
    
    print('RESULTADOS')
    print(f'Total de palabras: {total}')
    print(f'Palabras unicas: {unicas}')
    print(f'Conjunto de palabras: {palabras_set}')