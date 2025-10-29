from itertools import product
"""
product  module get the all possible combinations from the below lists
a=[1,2,3]
b=[0,2,3]
c=[1,2,4]
print(list(product(*(a,b,c))))
[(1, 0, 1), (1, 0, 2), (1, 0, 4), (1, 2, 1), (1, 2, 2), (1, 2, 4), (1, 3, 1), (1, 3, 2), (1, 3, 4), (2, 0, 1), (2, 0, 2), (2, 0, 4), (2, 2, 1), (2, 2, 2), (2, 2, 4), (2, 3, 1), (2, 3, 2), (2, 3, 4), (3, 0, 1), (3, 0, 2), (3, 0, 4), (3, 2, 1), (3, 2, 2), (3, 2, 4), (3, 3, 1), (3, 3, 2), (3, 3, 4)]

"""
n,m=[int (x) for x in input().split()]
l1=list()
for i in range(n):
    l=list(map(int , input().split()))[1:]
    l1.append(l)

r=map(lambda x:sum(i*i for i in x)%m,product(*l1))
print(max(r))

















"""
You are given a function f(X) = X2. You are also given K lists. The ith list consists of
Ni elements.

You have to pick one element from each list so that the value from the equation below is

maximized:

S=(f(X1)+f(X2)+ ... +f(Xk))%M
X; denotes the element picked from the ith list . Find the maximized value Smax
obtained.

% denotes the modulo operator.

Note that you need to take exactly one element from each list, not necessarily the largest
element. You add the squares of the chosen elements and perform the modulo operation.
The maximum value that you can obtain, will be the answer to the problem.

Input Format

The first line contains 2 space separated integers K and M.
The next K lines each contains an integer Ni, denoting the number of elements in the ith
list, followed by Ni space separated integers denoting the elements in the list.

Constraints

1≤K≤7

1 ≤ M ≤ 1000

1 < Magnitude of elemente in
nents in liet 10

Output Format

Output a single integer denoting the value Smax.

Sample Input

3 1000
254
3789
5 5 7 89 10

Sample Output

206

Explanation

Picking 5 from the 1st list, 9 from the 2nd list and 10 from the 3rd list gives the maximum S
value equal to (52 + 92 + 102)%1000 = 206.
"""