def calculate_price(price, has_discount_card, holiday):
    '''
    Рассчитывает окончательную стоимость товара с учетом всех скидок.
    '''

    if price > 30000:
        base_discount = 10
    elif price > 20000:
        base_discount = 7
    elif price > 15000:
        base_discount = 5
    elif price > 5000:
        base_discount = 3
    else:
        base_discount = 0

    card_discount = 5 if has_discount_card else 0

    holiday_discount = 3 if holiday else 0

    total_discount = base_discount + card_discount + holiday_discount

    if total_discount > 15:
        total_discount = 15

    final_price = price * (1 - total_discount / 100)
    final_price = round(final_price, 2)

    return final_price


price = float(input())
card_input = input()
has_discount_card = card_input.lower() == "да"

holiday_input = input()
holiday = holiday_input.lower() == "да"

print(calculate_price(price, has_discount_card, holiday))
