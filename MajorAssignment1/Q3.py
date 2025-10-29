def fun(str):
    w=str.split(" ")
    for i in w:
        if len(i)%2==0:
           print(i,end=" ")
def main():
    s1=input("Enter any string:")
    fun(s1)
if __name__=="__main__":
    main()