bull = 10
cow = 5
calf = 0.5
cash = 100


for n in range(1, 11):
     for k in range(1, 21):
        for m in range(1, 201):
            if bull * n + cow * k + calf * m == 100:
                print(f"На 100 рублей можно купить: {n} быков, {k} коров и {m} телят")