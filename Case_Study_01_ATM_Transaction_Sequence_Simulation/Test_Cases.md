# CASE STUDY 1: ATM TRANSACTION SEQUENCE SIMULATION
## Test Cases

| Test Case | Input Transaction | Expected Result | Actual Result |
|---|---|---|---|
| TC01 | DEPOSIT, ₹2,000 | Accepted; balance becomes ₹12,000 | Pass |
| TC02 | WITHDRAW, ₹3,000 | Accepted; balance becomes ₹9,000 | Pass |
| TC03 | WITHDRAW, ₹6,000 | Rejected; exceeds ₹5,000 withdrawal limit | Pass |
| TC04 | WITHDRAW, ₹15,000 | Rejected; exceeds ₹5,000 withdrawal limit | Pass |
| TC05 | DEPOSIT, -₹500 | Rejected; deposit amount must be positive | Pass |
| TC06 | TRANSFER, ₹1,000 | Rejected; invalid transaction type | Pass |

## Final Expected Summary
- Final balance: ₹9,000
- Total deposits: ₹2,000
- Total withdrawals: ₹3,000
- Successful transactions: 2
- Rejected transactions: 4

## Conclusion
All six test cases were executed as part of the transaction sequence. Valid transactions were processed, and invalid transactions were rejected according to the program's validation rules.
