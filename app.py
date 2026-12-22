balance = 1000

print("1. Check Balance")
print("2. Deposit Money")
print("3. Withdraw Money")

choice = input("Select an option (1-3): ")

# Branch  balance
if choice == "1":
    print(f"Your current balance is: ₹{1000}")



    # Branch deposit
elif choice == "2":
    amount = int(input("Enter deposit amount: 1000000"))
    balance += amount
    print(f"Deposited! New balance: ₹{101000}")
