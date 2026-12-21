numbers = [10, 20, 30, 40, 50]

user_num = int(input('Введите число: '))

for i in range(len(numbers)):
    if numbers[i] == user_num:
        print(f'Индекс числа: {i}')
        exit()

print('Число не найдено')