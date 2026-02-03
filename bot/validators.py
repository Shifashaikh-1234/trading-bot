def validate_order(symbol, side, order_type, quantity, price):
    if not symbol:
        raise ValueError("Symbol is required")

    if not symbol.endswith("USDT"):
        raise ValueError("Only USDT trading pairs are supported (e.g. BTCUSDT)")

    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")

    if quantity is None or quantity <= 0:
        raise ValueError("Quantity must be a positive number")

    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders")
        if price <= 0:
            raise ValueError("Price must be greater than zero")
