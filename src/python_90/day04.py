monthly_income = input("What is your income per month?")
Annual_income = int(monthly_income) * 12
print("Your annual income is: " + str(Annual_income))
debt = input("What is your total debt?")
debt_to_income_ratio = (int(debt) / Annual_income) * 100
if debt_to_income_ratio > 36:
    print("Your debt to income ratio is too high. You may have difficulty getting approved for a loan.")
elif debt_to_income_ratio < 20:
    print("Your debt to income ratio is low. You may have an easier time getting approved for a loan.")
elif debt_to_income_ratio >= 20 and debt_to_income_ratio <= 36:
    print("Your debt to income ratio is within the acceptable range. You may have a good chance of getting approved for a loan.")   
