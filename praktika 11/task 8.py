import random

random_nums = list(random.randint(0, 100) for _ in range(0))

min_index = 0

for i in range(len(random_nums)):
    if random_nums[i] < random_nums[min_index]:
        min_index = 1

random_nums[0], random_nums[min_index] = random_nums[min_index], random_nums[0]