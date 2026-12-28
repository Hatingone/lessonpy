n_num = int(input('Введите сколько раз будет происходить ввод: '))
strings = []

for _ in range(n_num):
    str_input = input('Введите что-нибудь: ')
    strings.extend(str_input)

print(strings)