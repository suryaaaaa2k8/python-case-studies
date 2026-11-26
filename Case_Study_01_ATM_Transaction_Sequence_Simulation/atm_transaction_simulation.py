# ATM Transaction Sequence Simulation

balance = 10000
total_deposits = 0
total_withdrawals = 0
successful_transactions = 0
rejected_transactions = 0

transactions = [
    ("DEPOSIT", 2000),
    ("WITHDRAW", 3000),
    ("WITHDRAW", 6000),
    ("WITHDRAW", 15000),
    ("DEPOSIT", -500),
    ("TRANSFER", 1000)
]

print("ATM TRANSACTION SIMULATION")
print("-----------------------")
print("Initial balance: Rs.", balance)


for transaction in transactions:

    transaction_type, amount = transaction

    print("\nTransaction:", transaction_type,
          "Amount: Rs.", amount)

    if transaction_type == "DEPOSIT":

        if amount > 0:
            balance = balance + amount
            total_deposits = total_deposits + amount
            successful_transactions = successful_transactions + 1
            print("Deposit successful.")

        else:
            rejected_transactions = rejected_transactions + 1
            print("Rejected: Deposit amount must be positive.")

    elif transaction_type == "WITHDRAW":

        if amount <= 0:
            rejected_transactions = rejected_transactions + 1
            print("Rejected: Amount must be positive.")

        elif amount > 5000:
            rejected_transactions = rejected_transactions + 1
            print("Rejected: Withdrawal limit exceeded.")

        elif amount > balance:
            rejected_transactions = rejected_transactions + 1
            print("Rejected: Insufficient balance.")

        else:
            balance = balance - amount
            total_withdrawals = total_withdrawals + amount
            successful_transactions = successful_transactions + 1
            print("Withdrawal successful.")

    else:
        rejected_transactions = rejected_transactions + 1
        print("Rejected: Invalid transaction type.")

print("\nTRANSACTION SUMMARY")
print("-----------------")
print("Final balance: Rs.", balance)
print("Total deposits: Rs.", total_deposits)
print("Total withdrawals: Rs.", total_withdrawals)
print("Successful transactions:", successful_transactions)
print("Rejected transactions:", rejected_transactions)