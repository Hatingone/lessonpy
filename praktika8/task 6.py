import random

wished_num = random.randint(1, 10)

for i in range(3):
    answered_num = int(input('Введите загаданное число по вашему мнению: '))
    if wished_num == answered_num:
        print('Ты угадал число!')
    elif i == 2:
        print(f'Число не угаданно. Оно было таким {wished_num}')
    elif answered_num > wished_num:
        print('Загаданное число меньше')
    elif answered_num < wished_num:
        print('Загаданное число больше')

