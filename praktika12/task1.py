numbers = [10, 5, 17, 3, 8]

print(f'Длина списка: {len(numbers)}')
print(f'Последний элемент списка: {numbers[-1]}')
print(f'Список в обратном порядке: {numbers[::-1]}')

if 5 and 17 in numbers:
    print('YES')
else:
    print('NO')

del numbers[0]
del numbers[-1]

print(f'Список без первого и последнего элемента: {numbers}')