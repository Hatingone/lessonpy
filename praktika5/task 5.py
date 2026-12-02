import math

def greedy_algorithm(amount, nominal):
    '''считаем сколько купюр выдать и узнаем остаток суммы для дальнейшего счета'''
    count = amount // nominal #сколько купюр
    remainder = amount % nominal #что осталось после выдачи купюры из суммы
    return count, remainder #берем из функции оба значения для счета выдачи нужных купюр

#задаём номиналы доступных купюр

#вводим сумму кратную 100
amount = int(input('Введите сумму для снятия кратную 100: '))

'''
назначение номинала для купюр 
переменные по типу count5000, count1000 и так далее существуют для записи количества нужных купюр для выдачи
а amount для постоянного хранения суммы после вычета купюры, определенного номинала в ней 
'''
count5000, amount = greedy_algorithm(amount, 5000)
count2000, amount = greedy_algorithm(amount, 2000)
count1000, amount = greedy_algorithm(amount, 1000)
count500, amount = greedy_algorithm(amount, 500)
count200, amount = greedy_algorithm(amount, 200)
count100, amount = greedy_algorithm(amount, 100)

#подробный отчет о выдаче
print("Отчёт о выдаче:")
print(f"5000: {count5000} шт")
print(f"2000: {count2000} шт")
print(f"1000: {count1000} шт")
print(f" 500: {count500} шт")
print(f" 200: {count200} шт")
print(f" 100: {count100} шт")
