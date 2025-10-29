def removeDuplicates(str):
    s=''
    for i in str:
        if i not in s:
            s+=i
    return s
def remove2(str):
    result="".join(dict.fromkeys(str))
    return result

def main():
    stn=input("Enter a string:")
    print(f"After removing duplicates:{removeDuplicates(stn)}")
    print(f"After removing duplicates:{remove2(stn)}")
if __name__=="__main__":
    main()