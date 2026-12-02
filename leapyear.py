year=int(input("Enter the year"))
if(year%400==0):
    if(year%4==0):
      print("Leap year")
    else:
        print("Not leap year")
else:
    print("NOT divide by zero")
