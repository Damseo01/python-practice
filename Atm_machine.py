correct_pin = "1234"
balance = 50000
attempts = 0

print("Welcome to Python ATM")

# PIN verification
while attempts < 3:
    pin = input("Enter your PIN: ")

    if pin == correct_pin:
        print("Access Granted!")
        break
    else:
        attempts += 1
        print("Incorrect PIN")

if attempts == 3:
    print("Account Locked")

else:
    # ATM menu
    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            print("Your balance is:", balance)

        elif choice == "2":
            amount = float(input("Enter amount to deposit: "))

            if amount > 0:
                balance += amount
                print("Deposit successful!")
                print("New balance:", balance)
            else:
                print("Invalid amount")

        elif choice == "3":
            amount = float(input("Enter amount to withdraw: "))

            if amount <= 0:
                print("Invalid amount")

            elif amount > balance:
                print("Insufficient balance")

            else:
                balance -= amount
                print("Withdrawal successful!")
                print("New balance:", balance)

        elif choice == "4":
            print("Thank you for using our ATM")
            break

        else:
            print("Invalid option. Please try again.")
