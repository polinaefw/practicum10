def convert_datetime(datetime_str):
    '''
    Преобразует дату и время из формата "MM/DD/YYYY HR:MIN:SEC" в "DD.MM.YY HR:MIN:SEC AM/PM".
    Выполняет проверку корректности входных данных.
    '''
    datetime_str = datetime_str.strip()

    try:
        date_part, time_part = datetime_str.split()
    except ValueError:
        print('Ошибка: Неверный формат. Ожидается: MM/DD/YYYY HR:MIN:SEC')
        return

    try:
        month, day, year = date_part.split('/')
    except ValueError:
        print('Ошибка: Неверный формат даты. Ожидается: MM/DD/YYYY')
        return

    try:
        hour, minute, second = time_part.split(':')
    except ValueError:
        print('Ошибка: Неверный формат времени. Ожидается: HR:MIN:SEC')
        return

    try:
        month = int(month)
        day = int(day)
        year = int(year)
        hour = int(hour)
        minute = int(minute)
        second = int(second)
    except ValueError:
        print('Ошибка: Все компоненты должны быть числами')
        return

    if month < 1 or month > 12:
        print('Ошибка: Месяц должен быть от 1 до 12')
        return

    days_in_month = [31, 29 if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0) else 28,
                     31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    if day < 1 or day > days_in_month[month - 1]:
        print(f'Ошибка: День должен быть от 1 до {days_in_month[month - 1]} для месяца {month}')
        return

    if year < 0 or year > 2026:
        print('Ошибка: Год должен быть от 0 до 2026')
        return

    if hour < 0 or hour > 23:
        print('Ошибка: Час должен быть от 0 до 23')
        return

    if minute < 0 or minute > 59:
        print('Ошибка: Минуты должны быть от 0 до 59')
        return

    if second < 0 or second > 59:
        print('Ошибка: Секунды должны быть от 0 до 59')
        return

    year_short = year % 100

    if hour == 0:
        hour_12 = 12
        period = 'AM'
    elif hour < 12:
        hour_12 = hour
        period = 'AM'
    elif hour == 12:
        hour_12 = 12
        period = 'PM'
    else:
        hour_12 = hour - 12
        period = 'PM'

    print(f'{day:02d}.{month:02d}.{year_short:02d} {hour_12:02d}:{minute:02d}:{second:02d} {period}')


datetime_input = input('Введите дату и время (MM/DD/YYYY HR:MIN:SEC): ')
convert_datetime(datetime_input)
