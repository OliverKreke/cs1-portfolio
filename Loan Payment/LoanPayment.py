#loanPayment.py

"""This program will calculate the montly loan payments using information from the user 
and create a table showing the calculated payments"""



def loan_payment(principle, ann_interest_rate, num_years):
    loan_payment = (principle * (ann_interest_rate / 12)) / (1 - (1 + (ann_interest_rate / 12) )** (-12 * num_years))
    return loan_payment

loan = int(input("Enter the loan amount:"))
rate = float(input("Enter annual rate as a decmal:"))
years = int(input("Enter the number of years of the loan:"))
month = 1
loan_lenght_months = 12 * years
monthly = loan_payment(loan, rate, years)
remaining_balance = loan


total = monthly * 12 * years
interest = total - loan

print(f"The monthly payment will be ${monthly: .2f}.")
print(f"The total payment over {years} years will be ${total: .2f}.")
print(f"The total interest paid over {years} years will be ${interest: .2f}.")


print("Loan Amorization Table:")

print("Month \t Interest Payment \t Principle Payment \t Remaining Balance")

while month <= loan_lenght_months:
    interest_payment = (remaining_balance * rate) / 12
    principle_payment = monthly - interest_payment
    remaining_balance = remaining_balance - principle_payment
    
    
    print(f"{month} \t \t {interest_payment:.2f} \t \t \t{principle_payment:.2f} \t \t \t \t{remaining_balance:.2f}")
    
    month +=1
    
    