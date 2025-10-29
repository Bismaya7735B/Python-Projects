import re
def is_valid_Email(email):
    pattern=r"^[a-z A-Z 0-9 ]+[.]*[a-z A-Z 0-9 ]*\@gmail\.com$"
    return bool(re.match(pattern,email))
def main():
    N=int(input("Enter no. of test cases:"))
    for _ in range(N):
        email=input("Enter email: ").strip()
        print(f"Valid Email:{is_valid_Email(email)}")
if __name__=="__main__":
    main()