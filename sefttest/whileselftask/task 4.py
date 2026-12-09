sequence_nums = []

while True:
    num_for_sequence = int(input('Введите оценку для ученика от 1 до 5: '))

    if 1 <= num_for_sequence <= 5:
        sequence_nums.append(num_for_sequence)
    else:
        print(f'Количество пятерок в последовательности = {sequence_nums.count(5)}')
        break
