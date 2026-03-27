def make_payment(P):
    '''
    Проверяет возможность оплаты по кредитной карте.
    '''
    CREDIT_LIMIT = 1000
    MIN_PAYMENT = 20

    if P < MIN_PAYMENT:
        print('Повторить попытку')
    elif P > CREDIT_LIMIT:
        print('Повторить попытку')
    else:
        print('Успех')


P = int(input())
make_payment(P)
