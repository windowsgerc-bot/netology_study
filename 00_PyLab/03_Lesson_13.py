# 10 из 11
def make_greeter(greeting):
    def greet(name):
        print(f'{greeting}, {name}!')

    return greet

greeting = "Привет"
make_greeter(greeting)("Мия")

# 11 из 11
def make_accumulator():
    total = 0

    def accumulator(n):
        nonlocal total
        total += n
        return total

    return accumulator

acc = make_accumulator()
acc(10)
acc(20)
print(acc(5))

