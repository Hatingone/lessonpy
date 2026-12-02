import math

def calculate_distance(x1, y1, x2, y2):
    '''вычисление расстояние между двумя точками'''
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def calculate_triangle_area(a, b, c):
    '''вычисление площади треугольника'''
    p = (a + b + c) / 2
    return math.sqrt(p * (p - a) * (p - b) * (p - c))
    '''в этой функции происходит вычисление площади треугольника с помощью формулы герона
    на вход идут длины трех сторон и после, вычисление площади'''

#здесь происходит ввод и вычисление точек (первая буква - название точки, вторая буква - ось координат)
print('Введите координаты точки A:')
ax = float(input('x: '))
ay = float(input('y: '))

print('Введите координаты точки B:')
bx = float(input('x: '))
by = float(input('y: '))

print('Введите координаты точки C:')
cx = float(input('x: '))
cy = float(input('y: '))

#вычисляем расстояние между точками (то есть длину сторон)
ab = calculate_distance(ax, ay, bx, by)
bc = calculate_distance(bx, by, cx, cy)
ca = calculate_distance(cx, cy, ax, ay)

#вычисление площади треугольника
calculated_triangle_area = calculate_triangle_area(ab, bc, ca)

print(f'Площадь треугольника = {calculated_triangle_area:.2f} см')
