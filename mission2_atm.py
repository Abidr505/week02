balance = 25000
correct_pin = "1234"
attempts = 0
max_attempts = 3
authenticated = False

print("Welcome to the ATM Machine!")


while attempts < max_attempts:
    entered_pin = input("\nEnter your 4-digit PIN: ")
    if entered_pin == correct_pin:
        print("Correct PIN! Access granted.")
        authenticated = True
        break
    else:
        attempts += 1
        remaining = max_attempts - attempts
        if remaining > 0:
            print(f"Wrong PIN! You have {remaining} attempt(s) left.")
        else:
            print("Your card has been blocked.")


if authenticated:
    while True:
        print(f"\nCurrent Balance: {balance} BDT")
        try:
            amount = int(input("Enter withdrawal amount (or 0 to cancel): "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

       
        if amount == 0:
            print("Transaction cancelled.")
            break
        elif amount < 0:
            print("Please enter a positive amount.")
            continue
        elif amount > 20000:
            print("Maximum withdrawal limit is 20,000 BDT per transaction.")
            continue
        elif amount > balance:
            print("Insufficient balance.")
            continue
        elif amount % 500 != 0:
            print("Please enter a multiple of 500 (e.g., 500, 1000, 1500).")
            continue

    
        notes_1000 = amount // 1000
        remainder = amount % 1000
        notes_500 = remainder // 500
        balance -= amount

        # 4. Receipt Output using f-string
        print("\n" + "=" * 34)
        print("       TRANSACTION RECEIPT")
        print("=" * 34)
        print(f"Amount Withdrawn : {amount} BDT")
        print(f"1000 BDT Notes   : {notes_1000}")
        print(f"500 BDT Notes    : {notes_500}")
        print(f"Remaining Balance: {balance} BDT")
        print("=" * 34)

        if balance < 500:
            print("\nInsufficient funds for any further withdrawals.")
            break

        again = input("\nDo you want to make another transaction? (y/n): ").strip().lower()
        if again != 'y':
            print("Thank you! Please take your card.")
            break
