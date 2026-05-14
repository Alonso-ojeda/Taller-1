print('bienvenido al programa de notas estudiantil')


notas = []

def agregar_nota(nota):
    global notas
    notas.append(nota)
    print(f'Nota {nota} guardada.')

def contar_notas():
    return len(notas)

def calcular_promedio():
    if contar_notas() == 0:
        return 0
    return sum(notas) / contar_notas()

def reinicio_notas():
    global notas
    notas = []
    print('Sistema reiniciado. Se han borrado todas las notas.')

def mostrar_estado():
    print('\n' + '='*30)
    print('      RESUMEN DEL SISTEMA')
    print('='*30)
    print(f'Total de notas:    {contar_notas()}')
    print(f'Promedio actual:   {calcular_promedio():.2f}')
    print(f'Notas ingresadas: {notas}')
    print('='*30)

opcion = 0
while opcion != 5:
    print('\n--- SISTEMA ESTUDIANTIL ---')
    print('1. Agregar nota')
    print('2. Ver promedio')
    print('3. Contar notas')
    print('4. Reiniciar sistema')
    print('5. Mostrar estado y salir')
    
    opcion = int(input('Elija una opción: '))
    
    if opcion == 1:
        nueva_nota = float(input('Ingrese la nota: '))
        agregar_nota(nueva_nota)
    
    elif opcion == 2:
        print(f'El promedio es: {calcular_promedio():.2f}')
        
    elif opcion == 3:
        print(f'Se han ingresado {contar_notas()} notas.')
        
    elif opcion == 4:
        reinicio_notas()
        
    elif opcion == 5:
        mostrar_estado()
        print('Saliendo del sistema.')
    
    else:
        print('Opción no válida.')