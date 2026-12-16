count_last = 0
count_3 = 0
count_even = 0
sum_l = 0
sum_m = 1
count_nums = 0

'''я сделал 6 разных циклов for для разных опций, 
а введеное число преобразую в строку,
 чтобы удобнее было перебирать цифры в числе'''

while True:
    num = int(input('Введите число (чтобы остановить программу введите 0): '))
    num_str = str(num)

    if num == 0:
        print('Вы остановили программу')
        break

    for i in str(num_str):
        if i == '3':
            count_3 += 1

    for j in str(num_str):
        if j == num_str[-1]:
            count_last += 1

    for k in str(num_str):
        k = int(k)
        if k % 2 == 0:
            count_even += 1

    for l in str(num_str):
        l = int(l)
        if l > 5:
            sum_l += l

    for m in str(num_str):
        m = int(m)
        if m > 7:
            sum_m *= m
        elif '7' not in num_str:
            sum_m = 1
        elif num_str.count('7') == 1:
            print(m)

    for n in str(num_str):
        if n == '0' or n == '5':
            count_nums += 1

    print(f'''
    количество цифр 3 в числе: {count_3}
    сколько раз в нём встречается последняя цифра: {count_last}
    количество чётных цифр: {count_even}
    сумму его цифр, больших пяти: {sum_l}
    произведение цифр, больших семи: {sum_m}
    сколько раз в нём встречаются цифры 0 и 5: {count_nums}''')


