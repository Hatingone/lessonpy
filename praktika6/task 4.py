
elephant_x1 = int(input('Введите номер первой клетки по строке: '))
elephant_y1 = int(input('Введите номер первой клетки по столбцу: '))
chessboard_x2 = int(input('Введите номер второй клетки по строке: '))
chessboard_y2 = int(input('Введите номер второй клетки по столбцу: '))

#логика заключается в том, что на шахматной доске четная сумма номеров клетки по столбцу и ряду будет четной (от этого исходит, что цвет клетки = белому
#а если клетки различаются по четности то и цвета будут разными

#проверка ввода (все четыре числа должны быть от 1 до 8)
if not (1 <= elephant_x1 <= 8 and 1 <= elephant_y1 <= 8 and
        1 <= chessboard_x2 <= 8 and 1 <= chessboard_y2 <= 8):
    print('ошибка ввода, введите цифры от 1 до 8')
    exit()

#chessboard_square1 = elephant_y1 + elephant_x1
#chessboard_square2 = chessboard_x2 + chessboard_y2

if abs(elephant_x1 - chessboard_y2) == abs(chessboard_x2 - chessboard_y2):
    print('YES')
else:
    print('NO')
