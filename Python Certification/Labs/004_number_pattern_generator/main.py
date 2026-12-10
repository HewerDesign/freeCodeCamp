def number_pattern(n):
    if not isinstance(n, int):
        return 'Argument must be an integer value.'
    if n < 1:
        return 'Argument must be an integer greater than 0.'

    pattern = ''
    for number in range(n):
        number = number + 1

        if number == 1:
            pattern += '1'
        else:
            pattern += ' ' + str(number)
    return pattern

print(number_pattern(4))