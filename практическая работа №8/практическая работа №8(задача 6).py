from random import *
num = randint(1, 10)

n = 0

for x in range(1, 4):
    print(f'попытка {x}')
    you_num = int(input('ввидите число: '))
    if you_num > num:
        print(f'загадано число меньше')
    elif you_num < num:
        print(f'загадано число больше')
    elif you_num == num:
        print(f'вы угадали число')
        n = n + 1
        break
if n == 1:
    print(f'вы угадали с {x} попытки')
else :
    print(f'загаданое число {num}')
    print(f'вы неугадали число')
