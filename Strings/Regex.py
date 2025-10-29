import re
string='abcd'
str1=re.match('a*',string)
str2=str1.group()
print(str2)#output-a