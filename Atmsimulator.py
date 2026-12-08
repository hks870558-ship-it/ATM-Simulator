#=================================================
#       PROJECT : ATM SIMULATOR
#=================================================

correct_pin = "1234"
balance = 10000
attempts = 3
transaction = []


#=================================================
#      FUNCTION CHECK PIN
#================================================

def check_pin():
    global attempts

    while attempts > 0:
        pin = input("ENTER ATM PIN:")

        if len(pin) != 4 or not pin.isdigit():
            print("Invalid PIN! PIN must be exactly 4 digits.")
            continue

        if pin == correct_pin:            
            print("\nLogin Successful")
            return True

        else:
            attempts-=1
            if attempts > 0:
                print("Wrong PIN. Attempts left:" , attempts)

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
            transaction.append("Deposit " + str(amount))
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
            transaction.append("Withdraw " + str(amount))
            print("Please correct your cash")
            print("New Balance :", balance)

    except ValueError:
        print("Please enter a Valid Amount")

#===============================================
#       TRANSACTION HISTORY
#==============================================

def transaction_history():
    print("\nTransaction History")

    if len(transaction) == 0:
        print("No Transaction Yet")

    else:
        for transactions in transaction:
            print(transactions)

#==========================================
#           MAIN  ATM  MENU      
# =========================================

def atm_menu():
    while True:

        print("\n===============ATM MENU=================")   

        print("1. Check Balance")
        print("2. Deposit")  
        print("3. Withdraw")
        print("4. Exit")

        print("=================================================")

        choice = input("Enter your choice:")

        if choice == "1":
            check_balance()

        elif choice == "2":
            deposit()

        elif choice == "3":
            withdraw()

        elif choice == "4":
            print("\nThank You!")

            transaction_history()
            break
        else:
            print("Invalid Choice. Please try again.")


#===================================================
#       MAIN PROGRAM
#===================================================

print("Welcome to ATM Simulator")

if check_pin():
    atm_menu()

#=======================================================
#             STUDENT MARKS MANAGER
# ======================================================

students = {"Aman": [85, 90, 78], "Riya": [92, 88, 95], "Zoya": [70, 65, 80]}

while True:
    print("\n--- Students Marks Manager ---")
    print("1. Add Student")
    print("2. View all")
    print("3. Show topper")
    print("4. Exit")

    choice = input("Enter your choice (1-4):")
    if choice == "1":
        name = input("Enter student name:")
        if name in students:
            print("Student already exists.")

        else:
            marks = []
            for i in range(1,4):
                while True:
                    mark = float(input(f"Enter mark {i} (0-100): "))
                    if 0 <= mark <= 100:
                        marks.append(mark)
                        break
                    else:
                        print("Invalid mark, try again.")
        students[name] = marks
        print(f"{name} added successfully.")

    elif choice == "2":
        for name, marks in students.items():
            avg = round(sum(marks)/len(marks),2)

            if avg >= 85:
                grade = "A"
            elif avg >= 70:
                grade = "B"
            elif avg >= 50:
                grade = "C"
            else:
                grade = "F"
            print(f"{name} {avg} {grade}")
    elif choice == "3":
        topper_name = ""
        highest_avg = -1

        for name, marks in students.items():
            avg = sum(marks)/len(marks)
            if avg > highest_avg:
                highest_avg = avg
                topper_name = name
            print(f"Topper: {topper_name}")
    elif choice == "4" :
        print("Goodbye!")
        break
    else:
        print("Invalid Choice. Please enter 1-4.")                                         