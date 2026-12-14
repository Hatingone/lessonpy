size = 8

for w in range(size):
    for b in range(size):
        if (w + b) % 2 == 0:
            print('B', end = '\t')
        else:
            print('W', end = '\t')

    print()