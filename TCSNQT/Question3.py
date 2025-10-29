def countSundays(start_day,noOfdays):
    days=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]
    index=days.index(start_day)
    num_of_sundays=0
    for i in range(noOfdays+1):
        if (days[index%7]=="Sunday"):
            num_of_sundays+=1
        index+=1
    return num_of_sundays
def main():
    s=input("Enter the current day:")
    n=int(input("Enter total no. of days:"))
    print(f"Total no. of Sundays from starting {s} in between {n} days is {countSundays(s,n)}")
if __name__=="__main__":
    main()