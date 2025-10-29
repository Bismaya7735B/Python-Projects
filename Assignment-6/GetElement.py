def main():
    l=[]
    while True:
        ele=input("Enter an element or press enter to stop:")
        if ele=='':
            break
        ele=ele.upper()
        l.append(ele)
    print(l)
if __name__=="__main__":
    main()