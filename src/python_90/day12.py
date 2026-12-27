from pathlib import Path #importing the Path class from the pathlib module to work with file paths
from csv import DictReader, DictWriter #importing the DictReader and DictWriter classes from the csv module to read and write CSV files

out = Path("output") #creating a Path object representing the "output" directory
out.mkdir(exist_ok=True) #creating the "output" directory if it doesn't exist
credit_card_transactions_path = out / "credit_card_transactions.csv" #creating a Path object representing the "credit_card_transactions.csv" file in the "output" directory
with open(credit_card_transactions_path, "w") as f: #opening the "credit_card_transactions.csv" file for writing
    pass #do nothing for now    

