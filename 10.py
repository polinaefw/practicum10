def print_numbers_with_allowed_digits(A, B):
    """
    Печатает в порядке возрастания все числа в диапазоне от A до B,
    которые состоят только из цифр {1, 3, 4, 8, 9}.
    """
    if A > B:
        A, B = B, A

    allowed_digits = {'1', '3', '4', '8', '9'}

    for num in range(A, B + 1):
        num_str = str(num)

        valid = True
        for digit in num_str:
            if digit not in allowed_digits:
                valid = False
                break

        if valid:
            print(num, end=" ")


A = int(input("Введите число A: "))
B = int(input("Введите число B: "))

print_numbers_with_allowed_digits(A, B)