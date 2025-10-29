def writedata3(filename):
    l=['This is line 1\n','This is line 2\n','Thus is line 3\n']
    f1=open(filename,"w")
    f1.writelines(l)
    f1.close()
    f1=open(filename,"r")

    line=f1.readline()
    print(f"First 4 characters of line 1 is {line[:4]},position:{f1.tell()}")
    line = f1.readline()
    print(f"First 4 characters of line 2 is {line[:4]},position:{f1.tell()}")
    line = f1.readline()
    print(f"First 4 characters of line 3is {line[:4]},position:{f1.tell()}")
    f1.seek(11)
    print(f"12th character is {f1.read(1)} ")
    f1.close()
def main():
    file_name=input("Enter file name:")
    print(f"data written successful in {file_name}")
    writedata3(file_name)
if __name__=="__main__":
    main()
