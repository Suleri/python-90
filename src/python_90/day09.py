def monthly_payment_calculator(loan_amount, interest_rate, loan_term):
    monthly_interest_rate = interest_rate / 12 / 100
    number_of_payments = loan_term * 12
    monthly_payment = (loan_amount * monthly_interest_rate) / (1 - (1 + monthly_interest_rate) ** -number_of_payments)
    return monthly_payment


def interest_principal_breakdown(loan_amount, interest_rate, loan_term):
    monthly_interest_rate = interest_rate / 12 / 100
    number_of_payments = loan_term * 12
    monthly_payment = monthly_payment_calculator(loan_amount, interest_rate, loan_term)
    breakdown = []
    for i in range(number_of_payments):
        interest_payment = loan_amount * monthly_interest_rate
        principal_payment = monthly_payment - interest_payment
        loan_amount -= principal_payment
        breakdown.append((interest_payment, principal_payment))
    return breakdown

def get_input_from_user():
    loan_amount = float(input("Enter the loan amount: "))
    interest_rate = float(input("Enter the annual interest rate (in %): "))
    loan_term = int(input("Enter the loan term (in years): "))
    return loan_amount, interest_rate, loan_term

def main():
    loan_amount, interest_rate, loan_term = get_input_from_user()
    monthly_payment = monthly_payment_calculator(loan_amount, interest_rate, loan_term)
    print(f"Your monthly payment is: ${monthly_payment:.2f}")

    breakdown = interest_principal_breakdown(loan_amount, interest_rate, loan_term)
    print("\nPayment Breakdown:")
    print("Month\tInterest\tPrincipal")
    for month, (interest_payment, principal_payment) in enumerate(breakdown, start=1):
        print(f"{month}\t${interest_payment:.2f}\t\t${principal_payment:.2f}")


main()