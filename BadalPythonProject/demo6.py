gender=input("What is your gender (M or F)?:")
first_name=input("Enter First Name:")
last_name=input("Enter Last Name:")
age=int(input("Enter your age:"))

if gender=="F" and age >= 20:
    married=input(f"Are you married {first_name} (Y or N)?:")
    if married == "Y":
        print(f"Then I'll call you Mrs.{first_name} {last_name}.")
    else:
        print(f"Then I'll call you Ms.{first_name} {last_name}.")
elif gender=="F" and age < 20:
    print(f"Then I'll call you {first_name} {last_name}")
elif gender=="M" and age >=20:
    print(f"Then I'll call you Mr.{first_name} {last_name}.")
elif gender=="M" and age < 20:
    print(f"Then I'll call you {first_name} {last_name}")
