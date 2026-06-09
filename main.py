def calculate_final_price(price, tax_rate=0.1, discount=5000):
    if not isinstance(price, (int, float)):
        raise TypeError("Price must be int or float")

    if price < 0:
        raise ValueError("Price cannot be negative")

    tax = price * tax_rate
    final_price = price + tax - discount

    return final_price


try:
    price_input = float(input("Nhap gia tri don hang: "))

    final_price = calculate_final_price(price_input)

    print("Tong hoa don thanh toan:", final_price)

except (TypeError, ValueError) as e:
    print("Loi:", e)