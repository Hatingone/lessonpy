n_num = int(input('Введите число: '))
nums_list = list()

for i in range(1, n_num + 1):
    if i % 2 == 1:
        nums_list.append(i)

print(f'Список четных чисел от 1 до n: {nums_list}')