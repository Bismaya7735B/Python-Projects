def func():
    l1 = list()
    l2 = list()
    for i in range(0,5):
        l1.append(i)  #0#3,1#0,4,2#3,1,5,3#0,4,2,6,4
        l2.append(i+3)#3#0,4#3,1,5#0,4,2,6#3,1,5,3,7
        l1,l2=l2,l1#l1=3,/0,4/3,1,5/0,4,2,6/3,1,5,3,7(final output)
    print(l1)      #l2=0,/3,1/0,4,2/3,1,5,3/0,4,2,6,4(final output)
    print(l2)
def main():
    func()
if __name__=="__main__":
    main()