def tip_calculator(bill_amount, tip_percentage):
    tip = bill_amount * (tip_percentage / 100)
    total_amount = bill_amount + tip
    return total_amount
bill=float(input("Enter the bill amount: "))
tip_percent=float(input("Enter the tip percentage: "))
total = tip_calculator(bill, tip_percent)
print(f"The total amount including tip is: {total}$")
print(f"The tip amount is: {total - bill}$")