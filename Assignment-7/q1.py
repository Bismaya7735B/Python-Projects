def copydata(file1,file2):
    src=open(file1,"r")
    dest=open(file2,"w")
    for line in src:
        dest.write(line+"\n")

    dest.close()
    src.close()

def main():
    f1=input("Enter file 1 name:")
    f2=input("Enter file 2 name:")
    copydata(f1,f2)
    print(f"Lines copied from {f1} to {f2} with new line")
if __name__=="__main__":
    main()