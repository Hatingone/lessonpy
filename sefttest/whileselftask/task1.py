NUM_FLAG = False

import random

wished_num = random.randint(1, 100)
attempt = 1


while True:
    ans_num = int(input('Введите число любое число и попробуйте угадать: '))

    if wished_num == ans_num:
        attempt += 1
        print(f'Ты угадал число! Твоё количество попыток = {attempt}')
        num_flag = True
        break

    elif ans_num > wished_num:
        attempt += 1
        print('Загаданное число меньше')

    elif ans_num < wished_num:
        attempt += 1
        print('Загаданное число больше')

'''я выяснил почему у меня до этого постоянно 
после ввода хоть чего нибудь, было бесконечным 
после того как я переместил int(input() в сам 
цикл while всё заработало как надо'''