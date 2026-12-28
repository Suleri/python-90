from csv import DictReader, DictWriter #importing the DictReader and DictWriter classes from the csv module to read and write CSV files
from pathlib import Path #importing the Path class from the pathlib module to work with file paths
out = Path("output") #creating a Path object representing the "output" directory

credit_card_transactions_path = out / "credit_card_transactions.csv" #creating a Path object representing the "credit_card_transactions.csv" file in the "output" directory

with open(credit_card_transactions_path, "r") as f: #opening the "credit_card_transactions.csv" file for reading
    csv_data = DictReader(f) #creating a DictReader object to read data from the CSV file
    print(csv_data.fieldnames) #printing the field names (column headers) of the CSV file
    print(list(csv_data)) #printing the data read from the CSV file as a list of dictionaries

with open(credit_card_transactions_path, "a", newline="") as f: #opening the "credit_card_transactions.csv" file for appending new data
    fieldnames = ["transaction_id", "date", "merchant", "category", "amount"] #defining the field names (column headers) for the new data
    writer = DictWriter(f, fieldnames=fieldnames) #creating a DictWriter object to write data to the CSV file
    new_transactions = [ #defining a list of new transactions to be added to the CSV file
        {"transaction_id": "T006", "date": "2026-12-12", "merchant": "Starbucks", "category": "Coffee", "amount": "5.75"},
        {"transaction_id": "T007", "date": "2026-12-15", "merchant": "Whole Foods", "category": "Groceries", "amount": "92.40"},
        {"transaction_id": "T008", "date": "2026-12-18", "merchant": "Uber", "category": "Transportation", "amount": "23.50"},
    ]
    writer.writerows(new_transactions) #writing the new transactions to the CSV file