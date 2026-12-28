import os
import time




# f = open('hello.txt', encoding='utf-8')
# print(f)
# print(type(f))
# data = f.read()
# print(data, type(data))
# f.close()

# with open('hello.txt', encoding='utf-8') as f:
#     print(f)
#     data = f.read()
#     print(type(data))
#     print(data)
#     is_closed(f)

# data += '\nНовая строка'
# print(data)

# with open('hello.txt', encoding='utf-8') as f:
#     print(f.readline().strip())
#     print(f.readline().strip())
#     print(f.readline().strip())
#     print(f.readline().strip())

def show_info(idx='всего текста', txt=''):
    print(f'Содержимое {idx}:\n {txt}', f'Тип данных: {type(txt)}', f'ID: {id(txt)}')

def is_closed(file_):
    if file_.closed:
        return f'закрыт'
    else:
        return f'открыт'
#
# with open('hello.txt', encoding='utf-8') as f:
#     lines = [line.strip() for line in f]
#     show_info(txt=lines)
#     for idx, line in enumerate(lines, start=1):
#         show_info(idx, line)
#
# is_closed(f)

with open('test.txt', 'w', encoding='utf-8') as f:
    f.write('Новый список игроков:\n')

with open('test.txt', 'r', encoding='utf-8') as f:
    show_info(txt=f.read())

with open('test.txt', 'a', encoding='utf-8') as f:
    f.write(f'Дмитрий, {time.time()}')

with open('test.txt', 'r', encoding='utf-8') as f:
    show_info(txt=f.read())

print(f'Путь к каталогу с файлом: {os.getcwd()}\n'
      f'Путь к файлу: {os.path.join(os.getcwd(), "test.txt")}\n'
      f'Состояние файла: {is_closed(f)}')

is_closed(f)



