full_marks=500
s1=int(input("Enter marks in s1:"))
s2=int(input("Enter marks in s2:"))
s3=int(input("Enter marks in s3:"))
s4=int(input("Enter marks in s4:"))
s5=int(input("Enter marks in s5:"))

total_marks=s1+s2+s3+s4+s5
percentage_of_marks=(total_marks/full_marks)*100

print("Total marks obtained =",total_marks)
#print("Percentage obtained =",percentage_of_marks,"%")
print(f"Percentage obtained = {percentage_of_marks}%")