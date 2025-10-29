distance_in_km=float(input("Enter the distance in Kilometers:"))
distance_in_meters=distance_in_km*1000
distance_in_centimeters=distance_in_km*(10**5)
distance_in_inches=(distance_in_km*39370.1)
print("Distance in inches from Kilometers:",round(distance_in_inches,3))
print("Distance in Centimeters from Kilometers:",round(distance_in_centimeters,3))
print("Distance in Meters from Kilometrs:",round(distance_in_meters,3))