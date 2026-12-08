COFEE = 120
TEA = 80
JUICE = 100
WATER = 50
LEMONADE = 90

#функция для правильного склонения слова "порция"
def get_portions_word(count):
    if count % 10 == 1 and count % 100 != 11:
        return "порция"
    elif count % 10 in (2, 3, 4) and count % 100 not in (12, 13, 14):
        return "порции"
    else:
        return "порций"

order_drink = input('Введите номер напитка или его название: ')
count_drink = int(input('Введите количество порций напитка: '))
promocode = input('Введите промокод: ')


#проверка промокода
discount = 0
if promocode == "STUDENT":
    discount = 0.20

portion_word = get_portions_word(count_drink)

match order_drink:
    case 'кофе' | '1':
        drink_name = "Кофе"
        price = COFEE
    case 'чай' | '2':
        drink_name = "Чай"
        price = TEA
    case 'сок' | '3':
        drink_name = "Сок"
        price = JUICE
    case 'вода' | '4':
        drink_name = "Вода"
        price = WATER
    case 'лимонад' | '5':
        drink_name = "Лимонад"
        price = LEMONADE
    case _:
        print("Ошибка: Такого напитка нет в меню.")
        exit()

total_sum = price * count_drink
final_sum = total_sum

#вывод чека (вынесен из match дабы не дублировать код)
print(f"""
╔══════════════════════════════════════════════════╗
║              🍩 КВИТАНЦИЯ КАФЕ 🍩               ║
╚══════════════════════════════════════════════════╝

Товар: {drink_name}
Цена за порцию: {price} руб
Количество: {count_drink} {portion_word}
Итоговая сумма: {total_sum} руб
""")

#вывод скидки если есть
if discount > 0:
    discount_amount = total_sum * discount
    final_sum = total_sum - discount_amount
    print(f"Скидка (промокод {promocode.upper()}): -{discount_amount:.0f} руб")

print(f"""
════════════════════════════════════════════════════

🔥 К ОПЛАТЕ: {final_sum:.0f} руб

════════════════════════════════════════════════════
""")