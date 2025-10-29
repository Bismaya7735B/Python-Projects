def replace(str):
    max_freq = 0
    freq_char = ''

    # Find the most frequent character
    for char in str:
        freq = 0
        for c in str:
            if c == char:
                freq += 1
        if freq > max_freq:
            max_freq = freq
            freq_char = char
            

    # Replace the most frequent character with '*'
    s = ''
    for char in str:
        if char == freq_char:
            s += '*'
        else:
            s += char

    return s

b = "hello"
print(replace(b))
