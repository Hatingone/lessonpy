prices = [100, 50, 200, 150]

print(f'Минимальное {min(prices)}')
print(f'Максимальное {max(prices)}')
print(f'Средняя цена {sum(prices)/len(prices)}')
print(f'Цены: {", ".join(map(str, prices))}') # через f-строку нельзя, только если через join


