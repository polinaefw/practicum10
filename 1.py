def count_letters(sentence):
    '''
    Подсчитывает и выводит количество гласных и согласных букв в предложении.
    '''
    vowels = 'аеёиоуыэюяАЕЁИОУЫЭЮЯ'
    consonants = 'бвгджзйклмнпрстфхцчшщБВГДЖЗЙКЛМНПРСТФХЦЧШЩ'

    vowels_count  = 0
    consonants_count = 0

    for letter in sentence:
        if letter in vowels:
            vowels_count += 1
        elif letter in consonants:
            consonants_count += 1

    print(vowels_count, consonants_count)

input_sentence = input()
count_letters(input_sentence)
