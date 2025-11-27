import sys

# Accept input using Jenkins parameters if passed
if len(sys.argv) > 2:
    initial_balance = float(sys.argv[1])
    deposit_amount = float(sys.argv[2])
else:
    initial_balance = float(input("Enter initial balance: "))
    deposit_amount = float(input("Enter deposit amount: "))

# Calculate updated balance
updated_balance = initial_balance + deposit_amount

# Display result
print("Initial Balance:", initial_balance)
print("Deposit Amount:", deposit_amount)
print("Updated Balance:", updated_balance)
