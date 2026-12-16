"""take an amount in rupees and convert it into dollars, euros and pounds"""
rupees = float(input("Enter the amount in rupees: "))
dollars = rupees / 70  # Assuming 1 dollar = 70 rupees
euros = rupees / 85   # Assuming 1 euro = 85 rupees
pounds = rupees / 100 # Assuming 1 pound = 100 rupees
print("The amount in dollars is:", dollars)
print("The amount in euros is:", euros)
print("The amount in pounds is:", pounds)