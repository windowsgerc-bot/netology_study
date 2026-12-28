# 11 из 11
import numbers
from ctypes.macholib.dyld import dyld_image_suffix
from idlelib.editor import keynames

data = [4, 1, 9, 2, 7]
# Три значения одним return
def analyze(numbers:list) -> tuple[int, int, int]:
    summa = sum(numbers)
    minimum = min(numbers)
    maximum = max(numbers)
    return summa, minimum, maximum


total, low, high = analyze(data)
print(total, low, high)

# 10 из 11
# Кортеж из двух значений и распаковка
def split_name(full:str) -> tuple[str, str]:
    first, last = full.split()
    return first, last

first_name, last_name = split_name("Мия Соколова")
print("-".join([first_name, last_name]))

# Аннотация типов в Python

def longest(words:list[str]) -> str | None:
    if len(words) == 0:
        return None
    return max(words, key=len)

list_1 = ["дом", "компьютер", "стол"]
list_2 = []
print(longest(list_1))
print(longest(list_2))

# *args и **kwargs
def volume(*args):
    width, height, depth = args
    return width * height * depth

dims = (2, 3, 4)
print(volume(*dims))

# 10 из 11
def biggest(*numbers):
    return max(numbers)

print(biggest(4, 9, 2, 7))

# 11 из 11
def describe(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

describe(city="Астана", year="2026")
