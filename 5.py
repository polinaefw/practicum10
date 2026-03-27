def calculate_card_value():
    '''
    Запрашивает у пользователя стоимость карты и возвращает
    денежный эквивалент с учетом бонусов.
    '''
    while True:

        if price == 5 or price == 10:
            bonus = 0
        elif price == 25:
            bonus = 3
        elif price == 50:
            bonus = 8
        elif price == 100:
            bonus = 20
        else:
            print('Ошибка: Недопустимая стоимость карты. Допустимые значения: 5, 10, 25, 50, 100')
            continue

        total_value = price + bonus
        return total_value


price = float(input())
print(calculate_card_value())
