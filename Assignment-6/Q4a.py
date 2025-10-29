def func():
    l1 = list()
    l2 = list()
    for i in range(0,5):
        l1.append(i)  #0,1,2,3,4
        l2.append(i+3)#3,4,5,6,7
    print(l1)
    print(l2)
def main():
    func()
if __name__=="__main__":
    main()