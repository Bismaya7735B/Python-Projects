import pandas as pd
import numpy as np
import math as m
import random
s={'x':[1,-1,3,-1,0,5,-2,-1,-1,2,3,-2],
    'y':[0,2,4,-1,0,-1,-3,-2,-2,3,2,-5],
    'labels':['A','B','B','C','C','A','A','A','A','A','B','C']
  }
s1=pd.DataFrame(s)
p=(2,2)
x=list(s1['x'])
y=list(s1['y'])
labels=list(s1['labels'])

distance=[]

for x2,y2,l in zip(x,y,labels):
    d=m.sqrt(pow(y2-p[1],2)+pow(x2-p[0],2))
    distance.append((d,(x2,y2),l))
distance.sort()
print(f'Distance of {p} from each point {distance}')
n=int(input("Enter the no. of neighbors:"))
nearest_points=distance[:n]
print(f'{n} Neighbors of {p} is {nearest_points}')
point_labels=[]
for label in nearest_points:
    point_labels.append(label[2])
print(point_labels)

freq={}
v1=[]
for i in point_labels:
    freq[i]=point_labels.count(i)
print((freq))
h=max(freq.values())
for k,v in freq.items():
    if v==h:
        v1.append(k)
print(f'Label of {p} is {random.choice(v1)}')