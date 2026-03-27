def print_common_multiples(A, B, N):
    '''
    Выводит на экран в порядке возрастания все общие кратные чисел A и B,
    не превосходящие N.
    '''
    found = False

    for i in range(1, N + 1):
        if i % A == 0 and i % B == 0:
            print(i, end=" ")
            found = True

    if not found:
        print('Общих кратных нет')
    else:
        print()


A = int(input())
B = int(input())
N = int(input())

if A <= 0 or B <= 0 or N <= 0:
    print('Ошибка: Все числа должны быть натуральными (больше 0)')
elif A > N or B > N:
    print('А и В должны быть больше N')
else:
    print_common_multiples(A, B, N)
