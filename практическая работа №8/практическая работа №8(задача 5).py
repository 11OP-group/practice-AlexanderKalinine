num = int(input('ввидите число вольше или равное 2: '))

max1 = 0
max2 = 0

for i in range(num):
    num = int(input('ввидите любое число: '))
    if num >  max1:
        max2 = max1
        max1 = num
    elif num >  max2:
        max2 = num

print(max1)
print(max2)
