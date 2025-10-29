from collections import defaultdict
if __name__=="__main__":


    n, m = map(int, input().split())
    d = defaultdict(list)

    for i in range(1, n + 1):
        s = input().rstrip()
        d[s].append(i)
    print(d)
    for i in range(m):
        s = input().rstrip()
        if s in d:
            print(' '.join(map(str, d[s])))
        else:
            print(-1)

"""
STDIN   Function
-----   --------
5 2     group A size n = 5, group B size m = 2
a       group A contains 'a', 'a', 'b', 'a', 'b'
a
b
a
b
a       group B contains 'a', 'b'
b

output:
1 2 4
3 5
"""