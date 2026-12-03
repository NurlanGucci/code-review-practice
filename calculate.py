VIP_DISCOUNT = 0.2
NEW_DISCOUNT = 0.05

def calculate_discount(price, customer_type):
    if price < 0:
        raise ValueError("price must be non-negative")
        
    if customer_type == "vip":
        return price * (1 - VIP_DISCOUNT)
    elif customer_type == "new":
        return price * (1 - NEW_DISCOUNT)
        
    return price