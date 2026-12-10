sequence_names = ['Александра']
between_names = 0

while True:
    name_for_sequence = input('Введите имя участника: ')

    if name_for_sequence == 'Александра':
        print('Нельзя вводить эти имена: ')
        break

    elif name_for_sequence == 'Левон':
        sequence_names.append('Левон')
        print('ввод окончен')
        break

    else:
        sequence_names.append(name_for_sequence)
        between_names += 1

sequence_names.remove('Александра')
print(f'Человек между Александрой и Левоном = {between_names}')