class Happy:
    def __init__(self):
        self.l1=[]
    def isHappyNumber(self,n):
        m=n
        while n!=1:
            s=0
            while n>0:
                d=n%10
                s+=d**2
                n//=10
            n=s
            if n==m:
                break
        if n==1:
            return True
        else:
            return False
class HappyNumbers:
    def __init__(self):
        self.l1 = []

    def isHappyNumber(self, n):
        visited = set()
        while n != 1:
            if n in visited:
                return False
            visited.add(n)
            s = 0
            while n > 0:
                d = n % 10
                s += d ** 2
                n //= 10
            n = s
        return True

    def printHappyNumber(self, lowerrange, upperrange):
        for i in range(lowerrange, upperrange):
            if self.isHappyNumber(i):
                self.l1.append(i)
        return self.l1

sol = HappyNumbers()
sol1=Happy()

def ishappynumber1(n):
    while n!=1 and n!=4:
        s=0
        while n>0:
            d=n%10
            s+=d**2
            n//=10
        n=s
    if n==1:
        return True
    return False

def printHappyNumbers(lrange,urange):
    for i in range(lrange,urange):
        if ishappynumber1(i):
            print(i,end=" ")

if __name__ == "__main__":
    n=37
    print(sol.isHappyNumber(n))
    print(sol1.isHappyNumber(n))
    print(ishappynumber1(n))
    printHappyNumbers(1,10)
    print(sol.printHappyNumber(1, 10))



