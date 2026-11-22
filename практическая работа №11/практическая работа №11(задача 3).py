for e in range(1, 151):
    e5 = e ** 5
    for a in range(1, 151):
        a5 = a ** 5
        for b in range(1, 151):
            b5 = b ** 5
            for c in range(1, 151):
                c5 = c ** 5
                d5 = (e5 - (a5 + b5 + c5))
                d = round(d5 ** (1/5))
                if d**5 == d5:
                    print(f'{e}**5 == {a}**5 + {b}**5 + {c}**5 + {d}**5')
                    break