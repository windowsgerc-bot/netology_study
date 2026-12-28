# 10 из 11
def is_palindrome(text):
    """Проверяет, читается ли текст одинаково в обе стороны."""
    return text == text[::-1]


print(is_palindrome("топот"))


# 11 из 11
def safe_divide(a, b):
    """Если делитель равен нулю, то функция возвращает None"""
    if b == 0:
        return None
    return a / b


print(safe_divide(10, 2))
print(safe_divide(5, 0))