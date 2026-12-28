input_str = input('Введите корректный путь файла: ')

strings_of_path = input_str.split('\\')

print(*strings_of_path, sep='\n')