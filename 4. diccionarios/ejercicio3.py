print('bienvenido al programa analizador de encuentas')

encuestas = {
    'satisfaccion': [],
    'recomendacion': [],
    'frecuencia_uso': []
}


def registrar_respuesta(pregunta, respuesta):
    global encuestas
    
    if pregunta in encuestas:

        encuestas[pregunta].append(respuesta.lower())
        print('Respuesta registrada correctamente')

    else:
        print('La pregunta no existe en el sistema')

def calcular_estadisticas():
    print('REPORTE FINAL DE ENCUESTAS')
    
    for pregunta, respuestas in encuestas.items():
        if not respuestas:
            print(f'Pregunta: {pregunta} - Sin respuestas aun')
            continue
            
        conteo = {}
        for r in respuestas:
            if r in conteo:
                conteo[r] += 1
            else:
                conteo[r] = 1
        
    
        mas_comun = max(conteo, key=conteo.get)
        total_respuestas = len(respuestas)
        
        print(f'Pregunta: {pregunta}')
        print(f'Total de respuestas: {total_respuestas}')
        print(f'Respuesta mas comun: {mas_comun} ({conteo[mas_comun]} veces)')
        

        print('Distribucion de porcentajes:')

        for opcion, cantidad in conteo.items():
            porcentaje = (cantidad / total_respuestas) * 100
            print(f'- {opcion}: {porcentaje:.1f}%')

opcion = 0
while opcion != 4:

    print('1. Responder encuesta (Satisfaccion, Recomendacion, Frecuencia_uso)')
    print('2. Ver respuestas acumuladas')
    print('3. Generar reporte estadistico')
    print('4. Salir')
    
    opcion = int(input('Seleccione una opcion: '))

    if opcion == 1:
        print('Preguntas disponibles: satisfaccion, recomendacion, frecuencia_uso')
        preg = input('Nombre de la pregunta: ').lower()
        resp = input('Su respuesta (ej: alta, media, baja / si, no): ')
        registrar_respuesta(preg, resp)

    elif opcion == 2:
        print(f'Estado actual: {encuestas}')

    elif opcion == 3:
        calcular_estadisticas()

    elif opcion == 4:
        print('Finalizando procesador de encuestas')