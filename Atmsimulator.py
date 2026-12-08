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