even = 0
for x in range(1, 11):
    num = int(input('ввидите чсло :'))
    if num%2 == 0:
        even = even+1
if even == 10:
    print('YES')
else :
    print('NO')