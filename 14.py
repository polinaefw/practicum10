def find_substring(string, substring, start=0, end=None):
    """
    Возвращает индекс первого вхождения подстроки в строке
    """
    if end is None:
        end = len(string)

    if start < 0:
        start = 0
    if end > len(string):
        end = len(string)

    len_sub = len(substring)
    if len_sub == 0:
        return start if start <= end else -1

    if start + len_sub > end:
        return -1

    bad_char = {}
    for i in range(len_sub - 1):
        bad_char[substring[i]] = len_sub - 1 - i

    i = start
    while i <= end - len_sub:
        j = len_sub - 1

        while j >= 0 and string[i + j] == substring[j]:
            j -= 1

        if j < 0:
            return i

        shift = bad_char.get(string[i + j], len_sub)
        i += shift

    return -1


def find_all_substrings(string, substring, start=0, end=None):
    """
    Возвращает строку, содержащую все индексы вхождений подстроки
    """
    if end is None:
        end = len(string)

    len_sub = len(substring)
    if len_sub == 0 or len_sub > len(string) or start >= end:
        return ""

    indices = []
    pos = start

    while True:
        pos = find_substring(string, substring, pos, end)
        if pos == -1:
            break
        indices.append(str(pos))
        pos += 1

    return ",".join(indices)


dna = input()
find = input()
print(find_substring(dna, find))
print(find_all_substrings(dna, find))