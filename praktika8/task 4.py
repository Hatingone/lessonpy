m_num = int(input('Введите стартовое количество организмов: '))
p_num = int(input('Введите среднесуточное увеличение в процентах: '))
n_num = int(input('Введите количество дней для размножения: '))

for i in range(1, n_num + 1):
    result_for_day = m_num * (1 + p_num/100) ** (i - 1)
    print(f'{i} день, популяция = {result_for_day}')

