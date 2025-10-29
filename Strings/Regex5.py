import re
string='Welcome to python shell'
str1=re.search('shel*',string)
str3=re.search('shel+',string)
str5=re.search('shel?',string)
if str1 is not None:
    str2=str1.group()
    str4=str3.group()
    str6=str5.group()
    print(str2)
    print(str4)
    print(str6)
else:
    print("Pattern not found in string")
