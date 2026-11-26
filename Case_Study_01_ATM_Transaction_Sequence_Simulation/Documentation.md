# CASE STUDY 1: ATM TRANSACTION SEQUENCE SIMULATION

## 1. Problem Statement

The ATM Transaction Sequence Simulation is a Python program designed to simulate basic ATM banking operations. It processes a sequence of deposits and withdrawals, validates transactions, maintains the account balance, and records successful and rejected transactions. The program also calculates the total amount deposited and withdrawn and displays a final transaction summary.

## 2. Objectives

- To simulate basic ATM banking operations.
- To implement deposit and withdrawal transactions.
- To validate transaction amounts and withdrawal limits.
- To maintain and update the account balance.
- To use conditional statements and loops for transaction processing.
- To store transactions using tuples and a list.
- To count successful and rejected transactions.

## 3. Assumptions

- The initial account balance is ₹10,000.
- The maximum withdrawal limit per transaction is ₹5,000.
- Deposits must be positive amounts.
- Withdrawals must be positive amounts.
- A withdrawal cannot exceed the available account balance.
- Invalid transaction types are rejected.
- Transactions are processed sequentially.

## 4. Algorithm

1. Start the program.
2. Initialize the account balance to ₹10,000.
3. Initialize deposit, withdrawal, successful transaction, and rejected transaction counters to zero.
4. Store the transactions in a list of tuples.
5. Display the initial account balance.
6. Process each transaction using a loop.
7. If the transaction is a deposit, check whether the amount is positive.
8. If valid, add the amount to the balance and deposit total.
9. If the transaction is a withdrawal, validate the amount, withdrawal limit, and available balance.
10. If valid, subtract the amount from the balance and update the withdrawal total.
11. Reject invalid transactions and update the rejection counter.
12. Display the final balance and transaction summary.
13. Stop.

## 5. Pseudocode

```text
BEGIN

    SET balance = 10000
    SET total_deposits = 0
    SET total_withdrawals = 0
    SET successful_transactions = 0
    SET rejected_transactions = 0

    STORE transactions in a list of tuples

    FOR each transaction IN transactions

        UNPACK transaction type and amount

        IF transaction type is DEPOSIT
            IF amount > 0
                ADD amount to balance
                ADD amount to total deposits
                INCREMENT successful transactions
            ELSE
                INCREMENT rejected transactions
            END IF

        ELSE IF transaction type is WITHDRAW
            IF amount <= 0
                REJECT transaction
            ELSE IF amount > 5000
                REJECT transaction
            ELSE IF amount > balance
                REJECT transaction
            ELSE
                SUBTRACT amount from balance
                ADD amount to total withdrawals
                INCREMENT successful transactions
            END IF

        ELSE
            REJECT transaction
        END IF

    END FOR

    DISPLAY final balance
    DISPLAY total deposits
    DISPLAY total withdrawals
    DISPLAY successful transactions
    DISPLAY rejected transactions

END
```

## 6. Test Cases

| Test | Transaction | Expected Result |
|---|---|---|
| 1 | Deposit ₹2,000 | Accepted |
| 2 | Withdraw ₹3,000 | Accepted |
| 3 | Withdraw ₹6,000 | Rejected – exceeds withdrawal limit |
| 4 | Withdraw ₹15,000 | Rejected – exceeds withdrawal limit |
| 5 | Deposit -₹500 | Rejected – deposit must be positive |
| 6 | Transfer ₹1,000 | Rejected – invalid transaction type |

## 7. Conclusion

The ATM Transaction Sequence Simulation was successfully implemented using Python. The program demonstrates the use of variables, lists, tuples, loops, conditional statements, operators, and transaction validation. It successfully processes valid transactions, rejects invalid transactions, updates the account balance, and generates a transaction summary.