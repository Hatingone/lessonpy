PAID = False

cost = int(input('Введите стоимость услуг ведьмака: '))
count = 0

while not PAID:
    if cost >= 25:
        cost -= 25
        count += 1
    elif cost >= 10:
        cost -=  10
        count += 1
    elif cost >= 5:
        cost -= 5
        count += 1
    elif cost >= 1:
        cost -= 1
        count += 1
    elif cost == 0:
        PAID = True
        print(f'Услуга оплачена. Чеканных монет для оплаты потребовалось = {count}')