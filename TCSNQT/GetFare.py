import math


def  getFare(source,dest):
    route=[["TH","GA","IC","HA","TE","LU","NI","CA"],[800,600,750,900,1400,1200,1100,1500]]

    fare=0.0

    if not(source in route[0] and dest in route[0]):
        print("Invalid Input")
        exit()
    if route[0].index(source)<route[0].index(dest):
        for i in range(route[0].index(source),route[0].index(dest)+1):
            fare+=route[1][i]

    elif route[0].index(dest)<route[0].index(source):
        for i in range(route[0].index(source)+1,len(route[0])):
            fare+=route[1][i]

        for i in range(route[0].index(dest)+1):
            fare+=route[1][i]

    return float(math.ceil(fare*0.005))




if __name__=="__main__":
    src="NI"
    dest="HA"
    print(f"Fare:{getFare(src,dest)}")
"""
A City Bus us a Ring Route Bus which runs in circular fashion.That is ,Bus once starts at the source bus stop , 
halts at each bus stop in its route and at the end it reaches the source bus stop again.
If there are n number of stops and if the bus satrts at Bus stop 1, then after nth bus stop, the next stop in the route
will be Bus stop number 1 always.

If there are n bus stops ,there will be n paths.One path connects two stops.Distances(in meteres) 
for all paths in Ring Route is given in an array Path[]as given below:[800,600,750,900,1400,1200,1100,1500]

Fare is determined based on the distance covered from the source to destination stop as distance between input
source and destination stops can be measured by looking at values in array Path[] and fare be calcul;ated as per following 
criteria.

If d=1000 meters,  then fare=5

(When calculating fare for others, the calculated fare containing any fractionvalue should be ceiled.
For example for distance 900m when fare initialy calculated is 4.5 which must be ceiled to 5)

"""