import re
def stats(file_name):
    f1=open(file_name,'r')

    content=f1.read()

    lines=len(re.split(r'\n',content))
    space=0
    for i in range(len(content)):
        if content[i]==' ' and content[i]!='\n':
            space+=1
    #alphabets=len(re.findall(r'',content))
    alphabets=""
    for i in range(len(content)):
        if content[i]!=' ' and content[i] not in alphabets:
            if 65<= ord(content[i])<=90 or 97<=ord(content[i])<=122:
                alphabets+=content[i]

    ucase=len(re.findall(r'[A-Z]',content))
    lcase=len(re.findall(r'[a-z]',content))

    words=content.split()
    wordswithvowels=0
    for word in words:
        if word[0] in 'aeiouAEIOU':
            wordswithvowels+=1

    print(f"No. of lines in {file_name} is {lines}")
    print(f"No. of spaces in {file_name} is {space}")
    print(f"No. of Alphabets in {file_name} is {len(alphabets)}")
    print(f"No. of Uppercases in {file_name} is {ucase}")
    print(f"No. of lowercases in {file_name} is {lcase}")
    print(f"No. of  words starts with vowels {file_name} is {wordswithvowels}")
def main():
    filename=input("Enter file name:")
    stats(filename)
if __name__=="__main__":
    main()
