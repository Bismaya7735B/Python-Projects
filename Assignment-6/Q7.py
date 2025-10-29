def fun(x):
    dect1={
        0:'Zero',1:'One',
        2:'Two' ,3:'Three',
        4:'Four',5:'Five',
        6:'Six',7:'Seven',
        8:'Eight',9:'Nine'
       }
    s=''
    while(x>0):
        digit=x%10
        x//=10
        s=dect1[digit]+" "+s
    return s

def main():
    n=int(input("Enter an integer:"))
    #print(fun(n))
    print(f" '{fun(n)}'")

if __name__=="__main__":
    main()