def print_fibonacci(n):
    '''
    Печатает первые N чисел последовательности Фибоначчи.
    '''

    a, b = 1, 1

    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b


n = int(input())
print_fibonacci(n)