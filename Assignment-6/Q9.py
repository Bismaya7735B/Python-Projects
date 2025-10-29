def main():
    vehicles = {'Bicycle', 'Scooter','Car', 'Bike', 'Truck', 'Bus', 'Rickshaw'}
    heavyVehicles = {'Rickshaw', 'Bus'}
    lightVehicles = {'Rickshaw', 'Scooter', 'Scooter', 'Bicycle'}

    lytVehicles = vehicles-heavyVehicles
    print(lytVehicles)#{'Bike', 'Truck', 'Bicycle', 'Car', 'Scooter'}

    hvyVehicles=vehicles-lightVehicles
    print(hvyVehicles)#{'Truck', 'Car', 'Bus', 'Bike'}

    averageweightvehicles=lytVehicles & hvyVehicles
    print(averageweightvehicles)#{'Truck', 'Car', 'Bike'}

    transport=lightVehicles | heavyVehicles
    print(transport)#{'Rickshaw', 'Bicycle', 'Scooter', 'Bus'}

    transport.add('Car')
    print(transport)#{'Rickshaw', 'Bicycle', 'Car', 'Scooter', 'Bus'}

    for i in vehicles:
        print(i)
    print(len(vehicles))#7
    print(min(vehicles))#Bicycle

    print(set.union(vehicles,lightVehicles,heavyVehicles))
#{'Rickshaw', 'Bike', 'Truck', 'Bicycle', 'Car', 'Scooter', 'Bus'}


if __name__=="__main__":
    main()
