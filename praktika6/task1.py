temperature = float(input('Введите свою температуру: '))
pressure = int(input('Введите своё давление: '))
pulse = int(input('Введите свой пульс: '))

if 36.0 <= temperature <= 37.0 and 110 <= pressure <= 130 and 60 <= pulse <= 100:
    print('У вас нормальное состояние')

elif ((35.0 <= temperature < 36.0 or 37.0 < temperature <= 38.0) and
    (105 <= pressure < 110 or 130 < pressure <= 140) and
    (55 <= pulse < 60 or 100 < pulse <= 110)):
    print(' Лёгкое недомогание')

elif (temperature < 35.0 or temperature > 38.0 or
      pressure < 105 or pressure > 140 or
      pulse < 55 or pulse > 110):
    print('Требуется врач')

else:
    print('Состояние не ясно, уточните данные')