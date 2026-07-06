def Check_Balance(amount):
    print(f"Balance is ₹{amount:.2f}")
def Deposit(amount):
    money=float(input("Enter the amount to add : "))
    amount += money
    print("Deposit successful")
    return amount
def Withdraw(amount):
    money=float(input("Enter the amount to withdraw: "))
    if money>amount:
        print(" Insufficient Balance!!")
        return amount
    amount -= money
    print(f"Withdraw is successful and the deducted amount is {money}")
    return amount
def ATM():
    Right_PIN="2004"
    amount=2000.0
    Pin=(input("Enter the PIN Number :"))
    if Pin != Right_PIN:
        print("WRONG PIN ! Access Denied")
        return 
    print("Login Successful")
    while True:
        print("\n...Menu Page...")
        print("1.Check Balance")
        print("2.Deposit")
        print("3.Withdraw")
        print("4.Exit")
        Choice=int(input("Enter the Choice: "))
        if Choice == 1:
            Check_Balance(amount)
        elif Choice == 2:
            amount=Deposit(amount)
        elif Choice == 3:
            amount=Withdraw(amount)
        elif Choice == 4:
            print("Thank you for Visiting ATM Services")
            break
        else:
            print("Invalid Choice")
            break
ATM()
        