print('===== 📋 меню =====')
print('№ | напток     | цена')
print('1 | кофе ☕️    | 120 руб.')
print('2 | чай ☕︎     | 80 руб.')
print('3 | сок 🍹     | 100 руб.')
print('4 | вода 💧    | 50 руб.')
print('5 | лимонад 🍯 | 90 руб.')

position = input('Ввидите номер позиции или ее название: ')
quantity = int(input('Ввидите количество порцый: '))
code = input('видите промокод (опционально) : ')
position_1 = 120
position_2 = 80
position_3 = 100
position_4 = 50
position_5 = 90
discount = 20

match position:
    case 'кофе'|'1':
        if code == '1987':
            print('товар : кофе ☕️')
            print(f'цена за порцию : {position_1}')
            print(f'количество : {quantity}')
            print(f'сумма: {(quantity * position_1)}')
            print(f'для вас действует скидка: {discount}%')
            print(f'===== к оплате {(quantity * position_1)*0.8} =====')
        else:
            print('товар : кофе ☕️')
            print(f'цена за порцию : {position_1}')
            print(f'количество : {quantity}')
            print(f'сумма: {(quantity * position_1)}')
            print(f'===== к оплате {(quantity * position_1)} =====')
    case 'чай'|'2':
        if code == '1987':
            print('товар : чай ☕️')
            print(f'цена за порцию : {position_2}')
            print(f'количество : {quantity}')
            print(f'сумма: {(quantity * position_2)}')
            print(f'для вас действует скидка: {discount}%')
            print(f'===== к оплате {(quantity * position_2)*0.8} =====')
        else:
            print('товар : чай ☕️')
            print(f'цена за порцию : {position_2}')
            print(f'количество : {quantity}')
            print(f'сумма: {(quantity * position_2)}')
            print(f'===== к оплате {(quantity * position_2)} =====')
    case 'сок'|'3':
        if code == '1987':
            print('товар : сок 🍹')
            print(f'цена за порцию : {position_3}')
            print(f'количество : {quantity}')
            print(f'сумма: {(quantity * position_3)}')
            print(f'для вас действует скидка: {discount}%')
            print(f'===== к оплате {(quantity * position_3)*0.8} =====')
        else:
            print('товар : сок 🍹')
            print(f'цена за порцию : {position_3}')
            print(f'количество : {quantity}')
            print(f'сумма: {(quantity * position_3)}')
            print(f'===== к оплате {(quantity * position_3)} =====')
    case 'вода'|'4':
        if code == '1987':
            print('товар : вода 💧')
            print(f'цена за порцию : {position_4}')
            print(f'количество : {quantity}')
            print(f'сумма: {(quantity * position_4)}')
            print(f'для вас действует скидка: {discount}%')
            print(f'===== к оплате {(quantity * position_4)*0.8} =====')
        else:
            print('товар : вода 💧')
            print(f'цена за порцию : {position_4}')
            print(f'количество : {quantity}')
            print(f'сумма: {(quantity * position_4)}')
            print(f'===== к оплате {(quantity * position_4)} =====')
    case 'лимонад'|'5':
        if code == '1987':
            print('товар : лимонад 🍯')
            print(f'цена за порцию : {position_5}')
            print(f'количество : {quantity}')
            print(f'сумма: {(quantity * position_5)}')
            print(f'для вас действует скидка: {discount}%')
            print(f'===== к оплате {(quantity * position_5)*0.8} =====')
        else:
            print('товар : лимонад 🍯')
            print(f'цена за порцию : {position_5}')
            print(f'количество : {quantity}')
            print(f'сумма: {(quantity * position_5)}')
            print(f'===== к оплате {(quantity * position_5)} =====')
    case _ :
        print('❌ Ошибка: неверная позиция')