def writeData(f1,f2):
    file1=open(f1,"w")
    l=["I am fine.\n","I am feeling great.\n","I am doing well in my acdemics.\n"]
    file1.writelines(l)
    file1.close()

    file1=open(f1,"r")
    file2=open(f2,"w")

    content=file1.read()
    for char in range(len(content)):
        if content[char]!=" ":
            if char%2==0:
               file2.write(content[char])

    file1.close()
    file2.close()
def main():
    file_name1=input("Enter 1st file name:")
    file_name2=input("Enter 2nd file name:")
    print(f"Data written successfully in {file_name2} from {file_name1} {writeData(file_name1,file_name2)}")

if __name__=="__main__":
    main()


