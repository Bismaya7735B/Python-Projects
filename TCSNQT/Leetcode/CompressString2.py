from itertools import *
if __name__=="__main__":
    n = input()

    for i, j in groupby(n):
        print(tuple([len(list(j)), int(i)]), end=' ')
