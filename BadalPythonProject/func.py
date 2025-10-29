def student(N,R,S):
    print("Name:",N)
    print("Regd.no:",R)
    print("Section:",S)
    return N,R,S
name=input("Enter name:")
redg=int(input("Enter registration number:"))
sec=input("Enter section:")
var1=student(name,redg,sec)
print(var1)