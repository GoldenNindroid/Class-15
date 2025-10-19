bill = float(input("Enter the bill: "))
payed = float(input("Enter the amount payed: "))
due = bill - payed
if due == 0:
    print("Payed, have a nice day!")
elif due<0:
    due * -1
    print("You have overpayed by $", due)
else:
    print("Please pay the full amount \n$", due, " is still due")