#=================================================
#       PROJECT : ATM SIMULATOR
#=================================================

correct_pin = "1234"
balance = 10000
attempt = 3
transaction = []


#=================================================
#      FUNCTION CHECK PIN
#================================================

def check_pin():
    global attempts

    while attempt > 0:
        pin = input("ENTER ATM PIN:")

        if pin == correct_pin:            
            print("\nLogin Successful")

        else:
            attempt-=1
            if attempt > 0:
                print("Wrong PIN. Attempts left:" , attempt)

            else:
                print("Card Blocked")
                return False
    return False

#=================================================
#        CHECK BALANCE
#=================================================

def check_balance():
    print("Your Current balance is:" , balance)

#=================================================
#      FUNCTION: DEPOSIT MONEY
#=================================================

def deposit():
    global balance

    try:
        amount = float(input("Enter Deposit amount:"))

        if amount > 0:
            balance += amount
            transaction.append("Deposit" + str(amount))
            print("Money deposited Successfully!")
            print("New Balance:", balance)

        else:
            print("Amount Must be Above 0.")

    except ValueError:
        print("Please Enter a valid Amount.")

#=============================================
# FUNCTION : WITHDRAW MONEY
#=============================================

def withdraw():
    global balance

    try:
        amount = float(input("Enter Withdrawal amount:"))


        if amount <= 0:
            print("Amount must be above 0.")

        elif amount > balance:
            print("Insufficient Balance")

        else:
            balance -= amount
            transaction.append("Withdraw" + str(amount))
            print("Please correct your cash")
            print("New Balance :", balance)

    except ValueError:
        print("Please enter a Valid Amount")

#===============================================
#       TRANSACTION HISTORY
# ==============================================

def transaction_history():
    print("\nTransaction History")

    if len(transaction) == 0:
        print("No Transaction Yet")

    else:
        for transactions in transaction:
            print(transaction)

            


        
