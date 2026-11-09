text = "Python это круто. Python это мощно. Python это лучший язык! Учи Python, учи."

words_list = text.lower().replace(".", "").replace("!", "").replace(",", "").split()
print(words_list)

words_dict = {}
for word in words_list:
    if word in words_dict:
        words_dict[word] += 1
    else:
        words_dict[word] = 1

print(words_dict)
print(f'Самое частое слово: {max(words_dict, key=words_dict.get)} - {max(words_dict.values())} раз(а)')

