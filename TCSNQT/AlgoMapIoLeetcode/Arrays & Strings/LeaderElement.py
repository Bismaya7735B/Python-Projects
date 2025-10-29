def leaderElement(l):
    a=[]
    for i in range(len(l)):
        for j in range(i+1,len(l)):
            if l[i]<l[j]:
                break
        if j==len(l)-1:
            a.append(l[i])
    return a

def leaderElementSum(l):
    a=[]
    n=len(l)
    max_right=l[n-1]
    a.append(max_right)
    for i in range(n-2,-1,-1):
        if l[i]>max_right:
            max_right=l[i]
            a.append(max_right)
    return sum(a),a



if __name__ == "__main__":
    print(leaderElement([16, 17, 4,3,5, 2]))  # Output: [17, 5, 3]
    print(leaderElementSum([16, 17, 4,3,5, 2]))  # Output: [17, 5, 3], 24
    print(leaderElementSum([12,13,45,78]))

"An element is said to be a leader element if it is greater than all of the elements present to it's right"
