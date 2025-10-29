import re


def countWords(str):
    w=len(re.split(r'\s',str))
    return (w)
def main():
    s=input("Enter any sentence:\n")
    print(f"No. of words is {countWords(s)}")
    print(f"No. of words is {countWords1(s)}")

def countWords1(str):
    words=len(re.findall(r'\s',str))
    return words+1
if __name__=="__main__":
    main()
