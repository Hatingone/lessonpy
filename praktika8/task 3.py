n_num = int(input('Введите целое число: '))
result = 0

for i in range(1, n_num + 1):
    if i % 2 == 0:
        result -= i
    else:
        result += i

print(f'вычисления знакопеременной суммы = {result}')