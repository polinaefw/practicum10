def seconds_since_new_year(datetime_str):
    """
    Вычисляет количество секунд, прошедших с начала года до указанной даты и времени.
    """
    datetime_str = datetime_str.strip()

    try:
        date_part, time_part = datetime_str.split()
    except ValueError:
        print("Ошибка: Неверный формат. Ожидается: MM/DD/YYYY HR:MIN:SEC")
        return None

    try:
        month, day, year = date_part.split('/')
    except ValueError:
        print("Ошибка: Неверный формат даты. Ожидается: MM/DD/YYYY")
        return None

    try:
        hour, minute, second = time_part.split(':')
    except ValueError:
        print("Ошибка: Неверный формат времени. Ожидается: HR:MIN:SEC")
        return None

    try:
        month = int(month)
        day = int(day)
        year = int(year)
        hour = int(hour)
        minute = int(minute)
        second = int(second)
    except ValueError:
        print("Ошибка: Все компоненты должны быть числами")
        return None

    if month < 1 or month > 12:
        print("Ошибка: Месяц должен быть от 1 до 12")
        return None

    if year < 1900 or year > 2026:
        print("Ошибка: Год должен быть от 1900 до 2026")
        return None

    days_in_month = [31, 29 if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0) else 28,
                     31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    if day < 1 or day > days_in_month[month - 1]:
        print(f"Ошибка: День должен быть от 1 до {days_in_month[month - 1]} для месяца {month}")
        return None

    if hour < 0 or hour > 23:
        print("Ошибка: Час должен быть от 0 до 23")
        return None
    if minute < 0 or minute > 59:
        print("Ошибка: Минуты должны быть от 0 до 59")
        return None
    if second < 0 or second > 59:
        print("Ошибка: Секунды должны быть от 0 до 59")
        return None

    days_passed = 0

    for i in range(month - 1):
        days_passed += days_in_month[i]

    days_passed += day - 1

    total_seconds = (days_passed * 24 * 60 * 60) + (hour * 60 * 60) + (minute * 60) + second

    return total_seconds


datetime_input = input("Введите дату и время (MM/DD/YYYY HR:MIN:SEC): ")
result = seconds_since_new_year(datetime_input)

if result is not None:
    print(f"Секунд с начала года: {result}")
