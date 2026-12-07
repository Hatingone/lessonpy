# здесь 10 раз проверяется каждое вводимое число на четность
for i in range(10):
    num = int(input('Введите число: '))
    if num % 2 == 0:
        print('YES')
    else:
        break

print('Вводите четное число')