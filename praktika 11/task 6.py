word = (input('Введите слово: '))

word.lower()
word = list(word.lower())

if word == word[::-1]:
    print('Это палиндром')
else:
    print('Это не палиндром')