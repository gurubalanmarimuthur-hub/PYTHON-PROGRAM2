balance = 1000000
amount = int(input("Enter amount: "))
if amount > 0:
    if amount % 100 == 0:
        if balance - amount >= 1000:
            balance = balance - amount
            print("Amount withdrawal successful")
            print("Available balance:", balance)
        else:
            print("Insufficient balance")
    else:
        print("Amount must be a multiple of 100")
else:
    print("Transaction cancelled")

              
