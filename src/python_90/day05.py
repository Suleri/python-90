from tablulate import tabulate
amortized_total = input("What is your loan total?")
duration = input("What is your loan duration in years?")
interest_rate = input("What is your interest rate?")
monthly_interest_rate = float(interest_rate) / 100 / 12
monthly_payment = (float(amortized_total) * monthly_interest_rate) / (1 - (1 + monthly_interest_rate) ** (-int(duration) * 12))
print("Your monthly payment is: " + str(round(monthly_payment, 2)))
for i in range(int(duration) * 12):
    interest_payment = float(amortized_total) * monthly_interest_rate
    principal_payment = monthly_payment - interest_payment
    amortized_total = float(amortized_total) - principal_payment
    