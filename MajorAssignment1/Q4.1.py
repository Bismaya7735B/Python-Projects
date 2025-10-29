import re

import re


def count_chars(s):
    # Find all uppercase characters
    uppercase = len(re.findall(r'[A-Z]', s))

    # Find all lowercase characters
    lowercase = len(re.findall(r'[a-z]', s))

    # Find all numeric characters
    numeric = len(re.findall(r'[0-9]', s))

    # Find all special characters excluding space and newline
    special = len(re.findall(r'(?! )[^\w\s]', s))

    return uppercase, lowercase, numeric, special




def main():
 s = "Hello! how are you?"
 uppercase, lowercase, numeric, special = count_chars(s)

 print("No. of uppercase characters =", uppercase)
 print("No. of lowercase characters =", lowercase)
 print("No. of numerical characters =", numeric)
 print("No. of special characters =", special)
if __name__=="__main__":
    main()
