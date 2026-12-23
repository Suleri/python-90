monthly_income = input("What is your income per month?")
Annual_income = int(monthly_income) * 12
print("Your annual income is: " + str(Annual_income))
debt = input("What is your total debt?")
debt_to_income_ratio = (int(debt) / Annual_income) * 100
print("Your debt to income ratio is: " + str(debt_to_income_ratio) + "%")
