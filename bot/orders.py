from typing import Optional
from bot.client import BinanceClient
from bot.logging_config import setup_logger

logger = setup_logger("orders")


def place_order(
    client: BinanceClient,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None
) -> dict:
    """Place an order and return the response."""
    try:
        response = client.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )
        logger.info(f"Order placed successfully | orderId={response.get('orderId')} status={response.get('status')}")
        return response
    except Exception as e:
        logger.error(f"Failed to place order: {e}")
        raise


def print_order_summary(symbol: str, side: str, order_type: str, quantity: float, price=None):
    print("\n" + "="*50)
    print("📋 ORDER REQUEST SUMMARY")
    print("="*50)
    print(f"  Symbol     : {symbol}")
    print(f"  Side       : {side}")
    print(f"  Type       : {order_type}")
    print(f"  Quantity   : {quantity}")
    if price:
        print(f"  Price      : {price}")
    print("="*50)


def print_order_response(response: dict):
    print("\n" + "="*50)
    print("✅ ORDER RESPONSE")
    print("="*50)
    print(f"  Order ID       : {response.get('orderId', 'N/A')}")
    print(f"  Status         : {response.get('status', 'N/A')}")
    print(f"  Executed Qty   : {response.get('executedQty', 'N/A')}")
    print(f"  Avg Price      : {response.get('avgPrice', 'N/A')}")
    print(f"  Symbol         : {response.get('symbol', 'N/A')}")
    print(f"  Side           : {response.get('side', 'N/A')}")
    print(f"  Type           : {response.get('type', 'N/A')}")
    print("="*50)
    print("🎉 Order placed successfully!\n")
