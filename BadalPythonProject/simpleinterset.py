principal=float(input("Enter Principal:"))
rate=float(input("Enter Rate:"))
time=float(input("Enter Time:"))

simple_interest=(principal*rate*time)/100

print(f"Simple Interset for {time}year at {rate}rate is {simple_interest}")