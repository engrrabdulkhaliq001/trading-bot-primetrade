"""
Order placement logic — wraps BinanceClient with business-level helpers.
"""

from typing import Any, Dict, Optional

from .client import BinanceClient, BinanceClientError
from .logging_config import setup_logger

logger = setup_logger("orders")


def _print_order_summary(order_type: str, symbol: str, side: str, quantity: float, price: Optional[float] = None, stop_price: Optional[float] = None):
    print("\n" + "=" * 50)
    print("         ORDER REQUEST SUMMARY")
    print("=" * 50)
    print(f"  Symbol     : {symbol}")
    print(f"  Side       : {side}")
    print(f"  Type       : {order_type}")
    print(f"  Quantity   : {quantity}")
    if price:
        print(f"  Price      : {price}")
    if stop_price:
        print(f"  Stop Price : {stop_price}")
    print("=" * 50)


def _print_order_response(response: Dict[str, Any]):
    print("\n📋 ORDER RESPONSE:")
    print(f"  Order ID      : {response.get('orderId', 'N/A')}")
    print(f"  Status        : {response.get('status', 'N/A')}")
    print(f"  Symbol        : {response.get('symbol', 'N/A')}")
    print(f"  Side          : {response.get('side', 'N/A')}")
    print(f"  Type          : {response.get('type', 'N/A')}")
    print(f"  Orig Qty      : {response.get('origQty', 'N/A')}")
    print(f"  Executed Qty  : {response.get('executedQty', 'N/A')}")
    avg_price = response.get('avgPrice') or response.get('price', 'N/A')
    print(f"  Avg Price     : {avg_price}")
    print(f"  Time in Force : {response.get('timeInForce', 'N/A')}")
    print()


def place_market_order(client: BinanceClient, symbol: str, side: str, quantity: float) -> Dict[str, Any]:
    """Place a MARKET order."""
    logger.info("Placing MARKET order | symbol=%s side=%s qty=%s", symbol, side, quantity)
    _print_order_summary("MARKET", symbol, side, quantity)

    try:
        response = client.new_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity,
        )
        _print_order_response(response)
        logger.info("MARKET order placed successfully | orderId=%s status=%s", response.get("orderId"), response.get("status"))
        print("✅ MARKET order placed successfully!")
        return response

    except BinanceClientError as e:
        logger.error("Failed to place MARKET order: %s", e)
        print(f"❌ Failed to place MARKET order: {e}")
        raise


def place_limit_order(client: BinanceClient, symbol: str, side: str, quantity: float, price: float) -> Dict[str, Any]:
    """Place a LIMIT order (GTC)."""
    logger.info("Placing LIMIT order | symbol=%s side=%s qty=%s price=%s", symbol, side, quantity, price)
    _print_order_summary("LIMIT", symbol, side, quantity, price=price)

    try:
        response = client.new_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC",
        )
        _print_order_response(response)
        logger.info("LIMIT order placed successfully | orderId=%s status=%s", response.get("orderId"), response.get("status"))
        print("✅ LIMIT order placed successfully!")
        return response

    except BinanceClientError as e:
        logger.error("Failed to place LIMIT order: %s", e)
        print(f"❌ Failed to place LIMIT order: {e}")
        raise


def place_stop_market_order(client: BinanceClient, symbol: str, side: str, quantity: float, stop_price: float) -> Dict[str, Any]:
    """Bonus: Place a STOP_MARKET order."""
    logger.info("Placing STOP_MARKET order | symbol=%s side=%s qty=%s stopPrice=%s", symbol, side, quantity, stop_price)
    _print_order_summary("STOP_MARKET", symbol, side, quantity, stop_price=stop_price)

    try:
        response = client.new_order(
            symbol=symbol,
            side=side,
            type="STOP_MARKET",
            quantity=quantity,
            stopPrice=stop_price,
        )
        _print_order_response(response)
        logger.info("STOP_MARKET order placed successfully | orderId=%s status=%s", response.get("orderId"), response.get("status"))
        print("✅ STOP_MARKET order placed successfully!")
        return response

    except BinanceClientError as e:
        logger.error("Failed to place STOP_MARKET order: %s", e)
        print(f"❌ Failed to place STOP_MARKET order: {e}")
        raise
