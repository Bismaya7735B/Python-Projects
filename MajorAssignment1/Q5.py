import re

IP=input("Enter an IP address:")

pattern="^((25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9]?[0-9])$"
if (re.search(pattern,IP)):
     print(f"{IP} is valid address")
else:
    print(f"{IP} is not valid adress")

