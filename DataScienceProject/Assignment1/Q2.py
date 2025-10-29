import matplotlib.pyplot as plt
year=[2020,2019,2018,2017,2016,2015,2014,2013,2012]
l=[2020,2019,2018,2017,2016,2015,2014,2013,2012]
app=[921261,929198,1043739,1186454,1194938,1304495,1356805,1282000,479651]

plt.scatter(year,app)
for x,y,l in zip(year,app,l):
    plt.annotate(l,xy=(x,y),xytext=(5,5),textcoords="offset points",color='red')
plt.title("Scatter Plot")
plt.xlabel("Year")
plt.ylabel("no. of Applocations")
plt.show()
# plt.scatter(year,app,marker='*')
# for x,y,l in zip(year,app,l):
#     plt.annotate(l,xy=(x,y),xytext=(5,5),textcoords="offset points", color='red')
# plt.title("Scatter Plot")
# plt.xlabel("Year")
# plt.ylabel("No. of Applications")
# plt.show()
