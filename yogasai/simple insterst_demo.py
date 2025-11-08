principal_amount = int(input("Enter Principal Amount: "))
number_of_years = int(input("Enter Number of Years: "))
rate_of_interst = int(input("Enter Rate of Interest: "))

interst_amount = int(principal_amount * rate_of_interst)
total_amount = principal_amount + interst_amount

print("principal_amount:",principal_amount)
print("Number of Years:",number_of_years)
print("Total Amount:",total_amount)
print("Total interst:",interst_amount)
print("Tital amount after ",number_of_years,"years:",total_amount)
