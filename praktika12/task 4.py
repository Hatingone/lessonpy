ip_address = input('Введите ip адрес: ')

split_dot = ip_address.split('.')
split_dot = [int(x) for x in split_dot]

if (len(split_dot) == 4 and
    split_dot[0] in range(0, 256) and
    split_dot[1] in range(0, 256) and
    split_dot[2] in range(0, 256) and
    split_dot[3] in range(0, 256)):
    print('ДА')
else:
    print('НЕТ')