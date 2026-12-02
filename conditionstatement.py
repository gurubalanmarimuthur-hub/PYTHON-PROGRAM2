#if statement
age=20
if age >= 18:
    print("ELIGIBLE FOR VOTE")

#if else statement
num =int(input("ENTER THE NUMBER"))
if (num%2!=0):
    print("ODD")
else:
    print("EVEN")
    
#if elif else statement
mark=int(input("Enter the mark:"))
if (mark>90):
    print("GRAGE A")
elif (mark>80):
    print("GRADE B")
elif (mark>70):
    print("GRADE C")
elif (mark>60):
    print("GRADE D")
elif (mark>50):
    print("GRADE E")
else:
    print("FAIL")

#nested if
username=input("enter username")
password=input("enter password")
if username == "guru":
 if password == "9999":
    print("login successful")
 else:
    print("wrong password")
else:
    print("wrong username")

#ternary operator
a=25
b=40
maximum =a if a > b else b
print("MAXIMUM:",maximum)

    
     
