a=int(input("enter the month: "))
m=12

if 1<=a<12:
    print(m,"-",a,"=",m-a,"month left in the year.")
elif a==12:
    print("you are in the last month of th eyea.r")
else:
        print("the month is not valid.")

b=int(input("enter the day: "))
y=360
if 1<=b<360:
   print(y,"-",b,"=",y-b,"the days left in the year.")
elif b==360:
    print("today is the last day of the year.")
else:
    print("the day is not valid.")

