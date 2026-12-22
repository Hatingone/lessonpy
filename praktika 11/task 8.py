import random

random_nums = [random.randint(0, 100) for _ in range(5)]
print(f'До: {random_nums}')

min_num_index = 0

for i in range(1, len(random_nums)):
    if random_nums[i] < random_nums[min_num_index]:
        min_num_index = i

random_nums[0], random_nums[min_num_index] = random_nums[min_num_index], random_nums[0]

print(f'После: {random_nums}')