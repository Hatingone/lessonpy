import random

random_nums = [random.randint(0, 100) for _ in range(5)]
print(f'До: {random_nums}')

#минимальный элемент
min_num_index = 0

for i in range(1, len(random_nums)):
    if random_nums[i] < random_nums[min_num_index]:
        min_num_index = i
'''перебираем индексы элементов, начиная с 1
элемент с индексом 0 уже приняли за текущий минимум (до этого на переменной min_num_index
если элемент с индексом i меньше текущего минимума, запоминаем его индекс в min_num_index'''

random_nums[0], random_nums[min_num_index] = random_nums[min_num_index], random_nums[0]

print(f'После: {random_nums}')