NUM_FLAG = False

import random

wished_num = random.randint(1, 100)
atttempt = 1
ans_num = int(input('Введите число: '))

while True:
    if wished_num == ans_num:
        atttempt += 1
        print(f'Ты угадал число! Твоё количество попыток = {atttempt}')
        num_flag = True
        break

    elif ans_num > wished_num:
        atttempt += 1
        print('Загаданное число меньше')

    elif ans_num < wished_num:
        atttempt += 1

        print('Загаданное число больше')
