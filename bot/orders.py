import logging
from .client import BinanceFuturesClient
from .validators import *

logger = logging.getLogger(__name__)

def place_order(client: BinanceFuturesClient, symbol: str, side: str,
                order_type: str, quantity: float, price: float = None):
    # Validation
    if not validate_symbol(symbol):
        raise ValueError(f"Invalid symbol: {symbol}")
    if not validate_side(side):
        raise ValueError(f"Invalid side: {side}")
    if not validate_order_type(order_type):
        raise ValueError(f"Invalid order type: {order_type}")
    if not validate_quantity(quantity):
        raise ValueError(f"Invalid quantity: {quantity}")
    if order_type.upper() == 'LIMIT' and not validate_price(price):
        raise ValueError(f"Invalid price: {price}")

    logger.info(f"Placing order: {symbol} {side} {order_type} qty={quantity} price={price}")
    
    try:
        order = client.place_order(symbol, side, order_type, quantity, price)
        
        # Print summary
        print("\n" + "="*50)
        print("ORDER PLACED SUCCESSFULLY!")
        print("="*50)
        print(f"Order ID: {order.get('orderId', 'N/A')}")
        print(f"Symbol: {order.get('symbol', 'N/A')}")
        print(f"Side: {order.get('side', 'N/A')}")
        print(f"Type: {order.get('type', 'N/A')}")
        print(f"Quantity: {order.get('origQty', 'N/A')}")
        print(f"Status: {order.get('status', 'N/A')}")
        
        if order.get('executedQty'):
            print(f"Executed Quantity: {order.get('executedQty')}")
        
        if order.get('avgPrice'):
            print(f"Average Price: {order.get('avgPrice')}")
        
        if order.get('price'):
            print(f"Price: {order.get('price')}")
        
        print("="*50)
        
        if order.get('status') == 'FILLED':
            print("✅ Order filled successfully!")
        elif order.get('status') == 'NEW':
            print("📝 Order placed and waiting for execution")
        else:
            print(f"⚠️ Order status: {order.get('status')}")
        
        return order
        
    except Exception as e:
        logger.error(f"Failed to place order: {e}")
        print(f"\n❌ ERROR: Failed to place order: {e}")
        raise