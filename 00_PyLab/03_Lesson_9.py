# 10 из 11
def resize(image, *, width, height):
    print(f'размер: {width}x{height}')


resize(image="фото", width=800, height=600)


# 11 из 11
def transfer(amount, *, from_account, to_account):
    print(f'{amount} с {from_account} на {to_account}')


transfer(500, from_account="A", to_account="B")