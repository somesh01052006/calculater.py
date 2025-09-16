print("enter year and month to see the calendar")
yy = int(input("enter year : "))
mm = int(input("enter month : "))
import calendar
print("your calendar is here : ",calendar.month(yy,mm))