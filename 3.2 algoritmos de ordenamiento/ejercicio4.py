print('bievenido al programa de sistemas por coordenadas')

import math

def calcular_area_triangulo(punto1, punto2, punto3):
    
    x1, y1 = punto1
    x2, y2 = punto2
    x3, y3 = punto3
    
    
    area = abs((x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)) / 2)
    return area

def calcular_distancia(p1, p2):
    
    return math.sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)

print('Ingrese las coordenadas para el vertice A:')
punto_a = (float(input('x: ')), float(input('y: ')))

print('Ingrese las coordenadas para el vertice B:')
punto_b = (float(input('x: ')), float(input('y: ')))

print('Ingrese las coordenadas para el vertice C:')
punto_c = (float(input('x: ')), float(input('y: ')))

area_total = calcular_area_triangulo(punto_a, punto_b, punto_c)

print(f'Punto A: {punto_a}')
print(f'Punto B: {punto_b}')
print(f'Punto C: {punto_c}')
print(f'El area del triangulo formado es: {area_total:.2f} unidades cuadradas')