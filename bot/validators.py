class ValidationError(Exception):
    """Custom validation exception."""
    pass


def validate_symbol(symbol: str):
    if not symbol:
        raise ValidationError("Symbol cannot be empty.")

    if not symbol.endswith("USDT"):
        raise ValidationError("Only USDT-M futures symbols are supported (e.g., BTCUSDT).")

    return symbol.upper()


def validate_side(side: str):
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValidationError("Side must be either BUY or SELL.")
    return side


def validate_order_type(order_type: str):
    order_type = order_type.upper()
    if order_type not in ["MARKET", "LIMIT", "STOP"]:
        raise ValidationError("Order type must be MARKET, LIMIT, or STOP.")
    return order_type



def validate_quantity(quantity: float):
    if quantity <= 0:
        raise ValidationError("Quantity must be greater than 0.")
    return quantity


def validate_price(order_type: str, price: float):
    if order_type == "LIMIT":
        if price is None:
            raise ValidationError("Price is required for LIMIT orders.")
        if price <= 0:
            raise ValidationError("Price must be greater than 0.")
    return price
