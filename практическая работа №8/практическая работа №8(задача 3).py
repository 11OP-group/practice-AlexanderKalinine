n = int(input('ввидите число n: '))
totle_sum = 0

for x in range(1, n+1):
    num = ((-1)**(x+1))*x
    totle_sum = totle_sum + num

print(totle_sum)