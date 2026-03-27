def check_message(message):
    '''
    Проверяет длину сообщения и возвращает его целиком или первые 160 символов.
    '''
    MAX_LENGTH = 160

    if len(message) < MAX_LENGTH:
        return message
    else:
        return message[:MAX_LENGTH]


message = input()
print(check_message(message))
