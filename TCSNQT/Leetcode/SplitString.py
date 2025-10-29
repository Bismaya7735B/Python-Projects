def split_string(line):
    a=line.split(" ")
    return '-'.join(a)
if __name__=="__main__":
    st=input("Enter a line:")
    print(split_string(st))