def dataWrite(filename):
    f=open(filename,"w")
    while True:
        data=input("Enter data in the file (or press enter to stop):")
        if data=="":
            break
        data=data.upper()
        f.write(data+"\n")
    f.close()
def main():
    fname=input("Enter file name:")
    dataWrite(fname)
    print(f"Data written into {fname} in new line and also captilaized..")
if __name__=="__main__":
    main()
