# Условие задачи
# На выборах мэра города жители голосуют за одного из трёх кандидатов. Каждый кандидат имеет номер (1, 2, 3).
# Нужно провести голосование и узнать имя победителя. Голоса могут разделиться!
#
# Задача:
#
# Реализуйте функцию vote, которая принимает список голосов и определяет номер победителя (того, кто набрал больше всего голосов):
#
# Если один кандидат набрал больше голосов, чем остальные, функция должна вернуть его номер.
# Если несколько кандидатов набрали одинаковое максимальное количество голосов, функция должна вернуть строку "Нужен второй тур выборов".
# Пример списка голосов:
#
# Входные данные:
# votes = [3, 2, 1, 3, 1, 3, 1, 3, 2, 2, 2, 2, 1, 1, 2]
#
# Результат:
# 2
#
# Входные данные:
# votes = [1, 2, 2, 3, 2, 1, 1, 3, 2, 3, 2, 2, 3, 3, 1, 2, 1, 3, 3, 1]
#
# Результат:
# Нужен второй тур выборов


# Глобальная переменная для хранения votes_count
votes_count_global = None

def check_votes_count(votes_count):
    """Функция для проверки подсчёта голосов (не изменяйте её)"""
    global votes_count_global
    votes_count_global = votes_count
    return votes_count

# Впишите ваше решение в функцию vote
def vote(votes):
    # используется для проверки корректности словаря
    # не убирайте эти две строки
    global votes_count_global
    votes_count_global = None

    # 1) создайте словарь для подсчёта голосов
    votes_count = {}
    for i in votes:
        if i in votes_count:
            votes_count[i] = votes_count[i] + 1
        else:
            votes_count[i] = 1
    print(votes_count)

    votes_count_global = check_votes_count(votes_count)

    max_votes = max(votes_count.values())
    # print(max_votes)

    winners = []

    for key, value in votes_count.items():
        if value >= max_votes:
            winners.append(key)
    # print(winners)

    if len(winners) > 1:
        result = "Нужен второй тур выборов"
    else:
        result = winners[0]

    # print(result)
    return result


if __name__ == '__main__':
    citizens_votes = [
        [3, 2, 3, 2, 1, 1, 1, 3, 1, 1],
        [1, 1, 2, 1, 2, 1, 3, 3, 3, 3, 2, 1, 2, 1, 1],
        [1, 2, 2, 3, 2, 1, 1, 3, 2, 3, 2, 2, 3, 3, 1, 2, 1, 3, 3, 1],
        [2, 2, 1, 3, 3, 2, 3, 1, 1, 2, 1, 2, 2, 2, 3],
        [3, 3, 2, 2, 1, 3, 1, 2, 3, 1, 2, 2, 1, 3, 3],
    ]

    print(vote(citizens_votes[0]))
    print(vote(citizens_votes[1]))
    print(vote(citizens_votes[2]))
    print(vote(citizens_votes[3]))
    print(vote(citizens_votes[4]))