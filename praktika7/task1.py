product_rating = int(input('Введите оценку для продукта от 1 до 10: '))

match product_rating:
    case 1 | 2 | 3:
        print(f'Рейтинг {product_rating} ➔ Плохой продукт ❌ не рекомендую пробовать')

    case  4 | 5 | 6:
        print(f'Рейтинг {product_rating} ➔ Средний продукт 😒 можно попробовать')

    case 7 | 8:
        print(f'Рейтинг {product_rating} ➔ Хороший ✅ рекомендую пробовать')

    case 9 | 10:
        print(f'Рейтинг {product_rating} ➔ Отличный продукт 🌟 Настоятельно рекомендую')

    case _:
        print('Ошибка ввода, введите нормальное значение')