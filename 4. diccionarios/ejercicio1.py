print('bienvenido sistema de gestion estudiantil')

estudiantes = {}

def agregar_estudiante(id_estudiante, nombre, edad, carrera):
    global estudiantes
    
    estudiantes[id_estudiante] = {
        'nombre': nombre,
        'edad': edad,
        'carrera': carrera,
        'materias': {}
    }
    print('Estudiante registrado')

def registrar_calificacion(id_estudiante, materia, nota):
    if id_estudiante in estudiantes:
        
        estudiantes[id_estudiante]['materias'][materia] = nota
        print('Calificacion guardada')
    else:
        print('Estudiante no encontrado')

def calcular_promedio(id_estudiante):
    notas = estudiantes[id_estudiante]['materias'].values()
    if not notas:
        return 0
    return sum(notas) / len(notas)

def buscar_por_carrera(nombre_carrera):
    encontrados = []
    for id_est, datos in estudiantes.items():
        if datos['carrera'].lower() == nombre_carrera.lower():
            encontrados.append(datos['nombre'])
    return encontrados

def generar_reporte():
    if not estudiantes:
        print('No hay datos')
        return
    
    print('REPORTE GESTION ESTUDIANTIL')
    for id_est, datos in estudiantes.items():
        promedio = calcular_promedio(id_est)
        print(f'ID: {id_est} | Nombre: {datos["nombre"]} | Carrera: {datos["carrera"]}')
        print(f'Notas: {datos["materias"]}')
        print(f'Promedio General: {promedio:.2f}')

opcion = 0
while opcion != 6:
    print('1. Registrar estudiante.')
    print('2. Registrar calificacion.')
    print('3. Buscar por carrera.')
    print('4. Mostrar reporte completo.')
    print('5. Salir.')
    
    opcion = int(input('Seleccione una opcion: '))

    if opcion == 1:
        identificador = input('Documento/ID: ')
        nom = input('Nombre: ')
        ed = int(input('Edad: '))
        car = input('Carrera: ')
        agregar_estudiante(identificador, nom, ed, car)
    elif opcion == 2:
        identificador = input('ID del estudiante: ')
        mat = input('Materia: ')
        val = float(input('Nota: '))
        registrar_calificacion(identificador, mat, val)
    elif opcion == 3:
        car_buscar = input('Carrera a buscar: ')
        lista = buscar_por_carrera(car_buscar)
        print(f'Estudiantes en {car_buscar}: {lista}')
    elif opcion == 4:
        generar_reporte()
    elif opcion == 5:
        print('Cerrando sistema')
        break