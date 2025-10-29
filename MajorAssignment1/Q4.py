s1=input("Enter any string:")
c,c1,c2,c3=0,0,0,0
for i in s1:
    if 97<= ord(i) <= 122:
        c+=1
    elif 65<= ord(i) <= 90:
        c1+=1
    elif 48<= ord(i) <=57:
        c2+=1
    elif i!=" ":
        c3+=1

print(f"No. of uppercase characters = {c}")
print(f"No. of lowercase characters = {c1}")
print(f"No. of numerical characters = {c2}")
print(f"No. of special characters = {c3}")

