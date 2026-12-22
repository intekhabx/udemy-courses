order_amount = int(input("Enter your order amount: "));

# ternery operator (if/else syntax)
# value_if_true if condition else value_if_false
output = "Devlivey is free" if order_amount >= 300 else "$30";
print(output);