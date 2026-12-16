for b in range(1, 11):
    for k in range(1, 21):
        for t in range(1, 201):
            if 10 * b + 5 * k + 0.5 * t == 100:
                print(f'{b} быков + {k} коров + {t} телят = 100')

