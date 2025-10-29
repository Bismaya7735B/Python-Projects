import matplotlib.pyplot as plt
cars=['Tata','Kia','MG','Hyundai','Maruti','Honda','Skoda','Mahindra','Renault','Toyota']
production=[2.2,2.5,3.6,5.5,4.5,1.2,3.3,8.9,6.5,7.6]
years=list(range(2011,2021))
plt.title('Production of Cars')
plt.xlabel('Years')
plt.ylabel('Production in Thousands')
for i in range(len(cars)):
    plt.scatter(x=years[i],y=production[i],label=cars[i])
plt.legend()
plt.show()