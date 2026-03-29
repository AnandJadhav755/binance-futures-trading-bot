def validate_symbol(symbol: str) -> bool:
    if not symbol or not isinstance(symbol, str):
        return False
    # Binance futures symbols: e.g., BTCUSDT, ETHUSDT
    return symbol.upper().endswith('USDT') and 4 <= len(symbol) <= 10

def validate_side(side: str) -> bool:
    return side.upper() in ('BUY', 'SELL')

def validate_order_type(order_type: str) -> bool:
    return order_type.upper() in ('MARKET', 'LIMIT')

def validate_quantity(quantity: float) -> bool:
    try:
        return float(quantity) > 0
    except (ValueError, TypeError):
        return False

def validate_price(price: float) -> bool:
    try:
        return float(price) > 0
    except (ValueError, TypeError):
        return False