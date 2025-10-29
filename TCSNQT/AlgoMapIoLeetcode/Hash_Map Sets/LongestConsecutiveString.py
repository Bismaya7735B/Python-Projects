def findLongestConsecutiveString(string):
    l1=list(string.lower())
    alphabet_set=set(l1)
    sequences=[]

    for ch in l1:
        if chr(ord(ch)+1) in alphabet_set:
            current_sequence=[ch]
            next_char=chr(ord(ch)+1)
            while chr(ord(ch)+1) in alphabet_set:
                ch=chr(ord(ch)+1)
                current_sequence.append(ch)
            if current_sequence not in sequences:
                sequences.append(current_sequence)
    max_length=0
    for i in sequences:
        if len(i)>max_length:
            max_length=len(i)
    return sequences,max_length

if __name__=="__main__":
    st="bcdefgl"
    print(findLongestConsecutiveString(st))