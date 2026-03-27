def is_prime(x):
    """
    Проверяет, является ли число простым.
    """
    return x > 1 and all(x%i != 0 for i in range(2, int(x ** 0.5) + 1))


def print_primes_up_to_n(N):
    """
    Выводит все простые числа от 1 до N.
    """
    for num in range(1, N + 1):
        if is_prime(num):
            print(num, end=" ")


N = int(input("Введите натуральное число N: "))
print_primes_up_to_n(N)
