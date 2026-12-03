def calculate_discount(price, customer_type):
    if customer_type == "vip":
        return price * 0.8
    elif customer_type == "new":
        return price * 0.95
    return price