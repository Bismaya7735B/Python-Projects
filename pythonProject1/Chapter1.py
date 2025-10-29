def f(a=1,b=2,c=3,d=4):
    return a+b+c+d
def main():
    #print('hello'*5-2)#error
    print(15>>1)
    print(15>>2)
    print(15>>3)
    print(15>>4)
    print(15>>5)
    print(8<<3)
    print(40>>3)
    print(f(a=2,d=8))
if __name__=="__main__":
    main()