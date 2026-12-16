for n in range(1, 14):
    for k in range(1, 13):
        for m in range(1, 12):
            if 28 * n + 30 * k + 31 * m == 365:
                print(f'{n} месяцев по 28 + {k} месяцев по 30 + {m} месяцев по 31 = 100')

