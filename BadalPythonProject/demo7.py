day=int(input("Enter number of the day:"))
after_days=int(input("Enter the no. of days after today: "))

future_days=(day+after_days)%7
today=''
if day==0:
    today='Sunday'
elif day==1:
    today='Monday'
elif day==2:
    today='Tuesday'
elif day==3:
    today='Wednesday'
elif day==4:
    today='Thursday'
elif day==5:
    today='Friday'
elif day==6:
    today='Saturday'

future_day=''
if future_days==0:
    future_day='Sunday'
elif future_days==1:
    future_day='Monday'
elif future_days==2:
    future_day='Tuesday'
elif future_days==3:
    future_day='Wednesday'
elif future_days==4:
    future_day='Thursday'
elif future_days==5:
    future_day='Friday'
elif future_days==6:
    future_day='Saturday'

print(f"Today is {today} and future day is {future_day}")