print('bienvenido al programa para convertir sus frases')

frase = input('indicame la frase a convertir: ')

minusculas = frase.lower()
print(minusculas)

mayusculas = frase.upper()
print(mayusculas)

palabras = frase.split()

numero_palabras = len(palabras)
print(f'el numero de palabras es: {numero_palabras}')

primera = palabras[0]
ultima = palabras[-1]

print(f'la primer palbra es: {primera}')
print(f'la ultima palabra es: {ultima}')