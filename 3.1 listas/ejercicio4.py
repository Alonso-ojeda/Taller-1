print('bienvenido al protrama para organizar estudiantes y calificaciones')


grupo_estudiantes = []

def agregar_estudiante(nombre):
    global grupo_estudiantes
    estudiante = {'nombre': nombre, 'notas': []}
    grupo_estudiantes.append(estudiante)
    print('Estudiante agregado correctamente')

def eliminar_estudiante(nombre):
    global grupo_estudiantes
    for estudiante in grupo_estudiantes:
        if estudiante['nombre'].lower() == nombre.lower():
            grupo_estudiantes.remove(estudiante)
            print('Estudiante eliminado')
            return
    print('No se encontro al estudiante')

def agregar_nota(nombre, nota):
    for estudiante in grupo_estudiantes:
        if estudiante['nombre'].lower() == nombre.lower():
            estudiante['notas'].append(nota)
            print('Nota registrada')
            return
    print('Estudiante no encontrado')

def promedio_estudiante(notas):
    if not notas:
        return 0
    return sum(notas) / len(notas)

def obtener_estadisticas_grupo():
    if not grupo_estudiantes:
        return 0, None, None
    
    suma_total = 0
    mejor_estudiante = grupo_estudiantes[0]
    peor_estudiante = grupo_estudiantes[0]
    
    for estudiante in grupo_estudiantes:
        promedio_actual = promedio_estudiante(estudiante['notas'])
        suma_total = suma_total + promedio_actual
        
        if promedio_actual > promedio_estudiante(mejor_estudiante['notas']):
            mejor_estudiante = estudiante
        if promedio_actual < promedio_estudiante(peor_estudiante['notas']):
            peor_estudiante = estudiante
            
    promedio_grupal = suma_total / len(grupo_estudiantes)
    return promedio_grupal, mejor_estudiante, peor_estudiante

def generar_reporte():
    print('REPORTE DEL GRUPO')
    if not grupo_estudiantes:
        print('No hay datos en el sistema')
        return

    for estudiante in grupo_estudiantes:
        promedio = promedio_estudiante(estudiante['notas'])
        print(f'Alumno: {estudiante["nombre"]} | Promedio: {promedio:.2f}')
    
    grupal, mejor, peor = obtener_estadisticas_grupo()
    print(f'Promedio del grupo: {grupal:.2f}')
    print(f'Mejor estudiante: {mejor["nombre"]}')
    print(f'Peor estudiante: {peor["nombre"]}')

opcion = 0
while opcion != 6:
    print('SISTEMA ESCOLAR')
    print('1. Agregar estudiante')
    print('2. Eliminar estudiante')
    print('3. Agregar nota a estudiante')
    print('4. Generar reporte completo')
    print('5. Ver mejor y peor estudiante')
    print('6. Salir')
    
    opcion = int(input('Seleccione una opcion: '))

    if opcion == 1:
        nombre_nuevo = input('Nombre del alumno: ')
        agregar_estudiante(nombre_nuevo)

    elif opcion == 2:
        nombre_borrar = input('Nombre del alumno a eliminar: ')
        eliminar_estudiante(nombre_borrar)
    
    elif opcion == 3:
        nombre_nota = input('Nombre del alumno: ')
        valor_nota = float(input('calificacion: '))
        agregar_nota(nombre_nota, valor_nota)

    elif opcion == 4:
        generar_reporte()
    
    elif opcion == 5:
        grupal, mejor, peor = obtener_estadisticas_grupo()
        if mejor:
            print(f'El mejor es {mejor["nombre"]} y el peor es {peor["nombre"]}')

    elif opcion == 6:
        print('Cerrando programa')