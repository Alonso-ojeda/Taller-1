print('bienvenido al programad de analicis academico')


estudiantes_sistemas = {'Ana', 'Luis', 'Carlos', 'Maria', 'Pedro'}
estudiantes_industrial = {'Luis', 'Elena', 'Pedro', 'sofia', 'Diego'}


def obtener_materias_comun():

    comunes = estudiantes_sistemas & estudiantes_industrial
    print('Estudiantes en ambas carreras (materias en comun):')
    print(comunes)
    return comunes

def obtener_total_estudiantes():

    todos = estudiantes_sistemas | estudiantes_industrial
    print('Lista completa de estudiantes unicos en la facultad:')
    print(todos)
    print(f'Total de personas: {len(todos)}')
    return todos

def obtener_estudiantes_exclusivos():

    solo_sistemas = estudiantes_sistemas - estudiantes_industrial
    solo_industrial = estudiantes_industrial - estudiantes_sistemas
    
    print('Estudiantes que solo pertenecen a Sistemas:')
    print(solo_sistemas)
    print('Estudiantes que solo pertenecen a Industrial:')
    print(solo_industrial)

def verificar_estudiante(nombre):

    todos = estudiantes_sistemas | estudiantes_industrial
    if nombre in todos:
        print(f'El estudiante {nombre} esta registrado')
    else:
        print(f'El estudiante {nombre} no existe en el sistema')

print(f'Sistemas: {estudiantes_sistemas}')
print(f'Industrial: {estudiantes_industrial}')

obtener_materias_comun()
obtener_total_estudiantes()
obtener_estudiantes_exclusivos()

nombre_busqueda = input('Ingrese nombre para verificar: ')
verificar_estudiante(nombre_busqueda)