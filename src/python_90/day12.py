from csv import DictReader, DictWriter
from pathlib import Path

out = Path("output")
out.mkdir(exist_ok=True)
credit_card_transactions_path = out / "credit_card_transactions.csv"

# Each dictionary is one row; the keys must match fieldnames
transactions = [
    {"transaction_id": "T001", "date": "2026-12-01", "merchant": "Trader Joe's", "category": "Groceries", "amount": "84.32"},
    {"transaction_id": "T002", "date": "2026-12-03", "merchant": "Shell", "category": "Gas", "amount": "52.10"},
    {"transaction_id": "T003", "date": "2026-12-05", "merchant": "Netflix", "category": "Entertainment", "amount": "17.99"},
    {"transaction_id": "T004", "date": "2026-12-08", "merchant": "Amazon", "category": "Shopping", "amount": "129.50"},
    {"transaction_id": "T005", "date": "2026-12-10", "merchant": "Delta, Inc.", "category": "Travel", "amount": "412.75"},
]

fieldnames = ["transaction_id", "date", "merchant", "category", "amount"]

# Write the file
with open(credit_card_transactions_path, "w", newline="", encoding="utf-8") as f:
    writer = DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(transactions)

# Read it back to confirm it worked
with open(credit_card_transactions_path, "r", newline="", encoding="utf-8") as f:
    reader = DictReader(f)

    print(reader.fieldnames)
    x = []
    for row in reader:
        x.append(float(row["amount"]))

    x.sort()  # Sort the list of amounts in ascending order
    print(x[-1],x[-2],x[-3])  # Print the three largest amounts