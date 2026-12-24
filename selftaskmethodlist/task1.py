prices_str = '100 50 200 150 75 300'
nums_ints = [int(x) for x in prices_str.split()]

nums_ints.remove(max(nums_ints))
nums_ints.append(int(0.5 * max(nums_ints)))

nums_ints.sort()

print(f"Отсортированный список: {', '.join(map(str, nums_ints))}")
print(f'Средняя цена: {sum(nums_ints)/len(nums_ints)}')