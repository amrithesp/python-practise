year=int(input("enter a year:"))
if year % 400 == 0:
    print("this year is leap year")
elif year % 100 ==0:
    print("this year is not a leap year")
elif year % 4 == 0:
    print("this year is leap year")
else:
    print("this is not the leap year")