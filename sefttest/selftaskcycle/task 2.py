num = int(input('Введите число: '))

while num >= 10:
    sum_nums = 0
    for i in str(num):
        sum_nums += int(i)
    num = sum_nums

print(f'Цифровой корень = {num}')