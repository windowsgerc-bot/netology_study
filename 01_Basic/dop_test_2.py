import ipaddress

logs = [
    "192.168.1.10 - SUCCESS",
    "10.0.0.5 - FAILED",
    "192.168.1.10 - SUCCESS",
    "172.16.0.2 - FAILED",
    "10.0.0.5 - FAILED",
    "10.0.0.5 - FAILED",
    "10.0.0.5 - FAILED",
    "192.168.1.10 - FAILED",
    "172.16.0.2 - SUCCESS"
]

# 1. get_unique_ips(logs) -> Множества (set)
# Функция должна вернуть множество всех уникальных IP-адресов, которые вообще стучались на сервер (неважно, успешно или нет).
# (Подсказка: используй split(" - ") и .add()).
# Ожидаемый результат: {'192.168.1.10', '10.0.0.5', '172.16.0.2'}

def get_unique_ips(logs) -> (set):
    unique_ips = set()
    for log in logs:
        unique_ips.add((log.split(" - ")[0]))
        # print(log)
    print(unique_ips)

# get_unique_ips(logs)

# 2. get_failed_ips(logs) -> Списки и строки
# Функция должна вернуть список IP-адресов, у которых статус "FAILED".
# В этом списке должны быть дубликаты (если один IP провалился 4 раза, он должен быть в списке 4 раза).
# (Подсказка: пройдись циклом, раздели строку, проверь статус через if).
# Ожидаемый результат: ['10.0.0.5', '172.16.0.2', '10.0.0.5', '10.0.0.5', '10.0.0.5', '192.168.1.10']

def get_failed_ips(logs) -> list:
    failed_ips = []
    for log in logs:
        if log.split(" - ")[1] == "FAILED":
            failed_ips.append(log.split(" - ")[0])

    print(failed_ips)

# get_failed_ips(logs)


# 3. get_attackers(failed_ips) -> Словари и условия
# Эта функция принимает список из прошлой задачи (с дублями). Она должна найти IP-адреса, которые провалились 3 и более раз
# (это признак брутфорс-атаки) и вернуть их в виде списка.
# (Подсказка: создай пустой словарь для подсчета, как мы делали с голосами. Посчитай, сколько раз встречается каждый IP.
# Затем пройдись по словарю и собери в список те IP, у которых значение >= 3).
# Ожидаемый результат: ['10.0.0.5'] (только он провалился 4 раза).

def get_attackers(logs) -> dict:
    attackers = dict()
    for log in logs:
        if log.split(" - ")[1] == "FAILED":
            if log.split(" - ")[0] in attackers:
                attackers[log.split(" - ")[0]] = attackers[log.split(" - ")[0]] + 1
            else:
                attackers[log.split(" - ")[0]] = 1

    for ip, count in list(attackers.items()):
        if count < 3:
            del attackers[ip]

    print(list(attackers))

# get_attackers(logs)


# 4. get_stats(logs) -> Финальный босс (Словари)
# Функция должна вернуть словарь, который покажет общую статистику: сколько было успешных входов (SUCCESS) и сколько неудачных (FAILED).
# (Подсказка: создай словарь {"SUCCESS": 0, "FAILED": 0}. Пройдись по логам, раздели строку и увеличивай нужный счетчик).
# Ожидаемый результат: {'SUCCESS': 3, 'FAILED': 6}

def get_stats(logs) -> dict:
    stats = dict()
    for log in logs:
        # print(log.split(" - ")[1])
        if log.split(" - ")[1] in stats:
            stats[log.split(" - ")[1]] = stats[log.split(" - ")[1]] + 1
        else:
            stats[log.split(" - ")[1]] = 1

    print(stats)

# get_stats(logs)
