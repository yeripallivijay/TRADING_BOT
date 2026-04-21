def validate_side(side):
    if side.upper() not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")
    return side.upper()

def validate_order_type(order_type):
    if order_type.upper() not in ["MARKET", "LIMIT", "STOP"]:
        raise ValueError("Order type must be MARKET or LIMIT")
    return order_type.upper()

def validate_quantity(qty):
    if float(qty) <= 0:
        raise ValueError("Quantity must be > 0")
    return float(qty)

def validate_price(price, order_type):
    if order_type in ["LIMIT", "STOP"]:
        if price is None:
            raise ValueError("Price required for LIMIT/STOP orders")
        if float(price) <= 0:
            raise ValueError("Price must be > 0")
        return float(price)
    return None