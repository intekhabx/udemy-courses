def generate_invoice(customer_name="Guest", *items: str, **charges: float) -> str:
    result = f"Invoice for {customer_name}:\n";
    
    if len(items) > 0:
        result += "Items:\n";
        for item in items:
            result += f"- {item}\n";

    total_amount_due = 0.0;

    if len(charges) > 0:
      result += "Charges:\n";
      for charge in charges:
        result += f"{charge.capitalize()}: {charges[charge]}\n"
        total_amount_due += charges[charge];
      

    result += f"Total Amount Due: {total_amount_due}";
    return result;

  
print(generate_invoice("pizza", "burger", "doubledeck", gst=18, delivery=15));