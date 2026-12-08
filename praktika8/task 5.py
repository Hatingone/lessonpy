n_num = int(input('Введите сколько раз вы будете вводить числа: '))
nums = []

if n_num >= 2:
    print('прошло проверку')
else:
    print('Введите число по-больше')

for i in range(n_num):
    variant_for_nums = int(input('Введите любое число: '))
    nums.append(variant_for_nums)

print((f'Максимальное число: {max(nums)}'))
nums.remove(max(nums))
print(f'Второе максимальное число: {max(nums)}')