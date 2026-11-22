days_in_n = 28
days_in_k = 30
days_in_m = 31


for n in range(1, 13):
     for k in range(1, 13):
        for m in range(1, 13):
            if days_in_n * n + days_in_k * k + days_in_m * m == 365 and n + k + m == 12:
                print (f'в не високосном году может быть {n} месяцев по 28 дней {k} месяцев по 30 дней {m} месяцев по 31 дней')