n=int(input(("Enter no. of terms:")))
j=int(input("Enter starting integer:"))
it=int(input("Enter the step value:"))
def harmonic1(x,y,z):
    t=0
    for i in range(y,(x*z)+1,z):#y=starting int ,x=num of terms,z=step value
        t+=(1/i)
    H=x/t
    return H
Harmonic_Mean=harmonic1(n,j,it)
print("Harmonic mean=",Harmonic_Mean)