def writeOddLines(filename1,filename2):
    f1=open(filename1,"r")
    f2=open(filename2,"w")
    lineno=1
    for line in f1:
        if lineno%2!=0:
            f2.write(line)
        lineno+=1
    f2.close()
    f1.close()
def main():
    fname1=input("Enter file name:")
    fname2=input("Enter file name ")
    writeOddLines(fname1,fname2)
    print(f"Alternate lines added to {fname2} from {fname1}")
if __name__=="__main__":
    main()
