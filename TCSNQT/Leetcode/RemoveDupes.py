def remove_duplicates(strings):
    result = []
    for s in strings:
        new_string = []
        for char in s:
            if char not in new_string:
                new_string.append(char)
        result.append("".join(new_string))
    return result

# Example usage
if __name__=="__main__":
    strings = ['AAB', 'CAA', 'ADA','DAADBC']
    output = remove_duplicates(strings)
    for i in output:
        print(i)

