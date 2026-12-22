users = [
  {"name": "Hitesh", "total_spent": 100, "coupon": "H10"},
  {"name": "Piyush", "total_spent": 80, "coupon": "P20"},
  {"name": "Rohan", "total_spent": 50, "coupon": "R0"},
]

coupon_codes_discount = {
  "H10": (0.4, 0), # (percentage discount, flat discount)
  "P20": (0.2, 0), # (0.20%, 0 flat)
  "R0": (0, 10),   # (0%, 10 Rs flat)
}


for user in users:
    percentage_discount, flat_discount = coupon_codes_discount.get(user["coupon"], (0, 0));
    discount = user["total_spent"] * percentage_discount + flat_discount;
    print(f"{user['name']} got Rs.{discount} discount on spent Rs.{user['total_spent']}");
