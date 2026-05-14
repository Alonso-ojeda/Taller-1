print('bienvenido al gestor de biblioteca con tuplas')


biblioteca = []

def agregar_libro(titulo, autor, anio, genero):
    global biblioteca

    libro = (titulo, autor, anio, genero)
    biblioteca.append(libro)
    print('Libro registrado')

def buscar_por_autor(nombre_autor):

    encontrados = []
    for libro in biblioteca:
        if nombre_autor.lower() in libro[1].lower():
            encontrados.append(libro)
    return encontrados

def organizar_por_anio():
    global biblioteca

    biblioteca.sort(key=lambda libro: libro[2])
    print('Biblioteca organizada por año')

def mostrar_biblioteca():
    if not biblioteca:
        print('No hay libros registrados')
        return

    for libro in biblioteca:
        titulo, autor, anio, genero = libro
        print(f'Titulo: {titulo} | Autor: {autor} | Año: {anio} | Genero: {genero}')


opcion = 0
while opcion != 5:
    print('GESTOR DE BIBLIOTECA')
    print('1. Agregar libro')
    print('2. Buscar por autor')
    print('3. Organizar por año')
    print('4. Mostrar biblioteca')
    print('5. Salir')
    
    opcion = int(input('Seleccione una opcion: '))

    if opcion == 1:
        t = input('Titulo: ')
        a = input('Autor: ')
        y = int(input('Año: '))
        g = input('Genero: ')
        agregar_libro(t, a, y, g)
    elif opcion == 2:
        nombre = input('Nombre del autor: ')
        resultados = buscar_por_autor(nombre)
        for r in resultados: print(r)
    elif opcion == 3:
        organizar_por_anio()
    elif opcion == 4:
        mostrar_biblioteca()
    elif opcion == 5:
        print('Cerrando sistema')