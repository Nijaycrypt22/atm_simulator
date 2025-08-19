# Show Welcome message
print("WELCOME TO MEST ATM")
print("Please insert your atm card")

# Ask user to insert the card
user_card_name = input("Enter your name>> ") 
user_card_number = int(input("Enter your serial number>> "))

# Set PIN and starting balance
user_pin = 4190
current_balance = 10000.00
transaction_history = [] # Store history

# Function: Print Receipt
def print_receipt(transaction_type, amount, balance):
    print("\n--------------------------")
    print(" ATM RECEIPT ")
    print(f"Transaction: {transaction_type}")
    print(f"Amount: {amount}")
    print(f"Balance: {balance}")
    print("Date: No timestamp") # Keeping simple, no imports
    print("--------------------------\n")

# PIN authentication
def pin_authentication():
    while True:
        try:
            pin = int(input("Enter your pin>> "))
            if pin == user_pin:
                print("Login Successful")
                break
            else:
                print("Authentication Failed")
        except ValueError:
            print("Invalid pin - Try again!")

pin_authentication()

# Withdrawal function
def withdrawal():
    global current_balance
    amount = float(input("Enter the amount>> ")) 
    if amount <= 0:
        print("Invalid input")
    elif amount <= current_balance:
        current_balance -= amount
        print("Withdrawal successful, please take your cash.")
        transaction_history.append(f"Withdrew {amount} | Balance: {current_balance}")
        print_receipt("Withdrawal", amount, current_balance)
    else:
        print("Insufficient balance")

# Deposit function
def deposit():
    global current_balance
    amount = float(input("Enter amount to deposit>> "))
    if amount <= 0:
        print("Invalid deposit amount")
    else:
        current_balance += amount
        print(f"Deposit successful! New balance: {current_balance}")
        transaction_history.append(f"Deposited {amount} | Balance: {current_balance}")
        print_receipt("Deposit", amount, current_balance)

# Check balance
def check_balance():
    print(f"Your balance is Ghs {current_balance}")

# Show transaction history
def show_history():
    if len(transaction_history) == 0:
        print("No transactions yet.")
    else:
        print("\nTransaction History:")
        for record in transaction_history:
            print(record)

# Display menu repeatedly
def choices():
    while True:
        print("\n----- ATM MENU -----")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdrawal")
        print("4. Transaction History")
        print("5. Exit")

        option = input("Choose an option>> ")

        if option == "1":
            check_balance()
        elif option == "2":
            deposit()
        elif option == "3":
            withdrawal()
        elif option == "4":
            show_history()
        elif option == "5":
            print("Thank you for using MEST ATM. Goodbye!")
            break
        else:
            print("Invalid option! Please choose again.")

# Start menu loop
choices()