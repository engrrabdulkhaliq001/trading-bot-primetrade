import argparse
import os
import sys

from dotenv import load_dotenv

from bot.client import BinanceClient, BinanceClientError
from bot.logging_config import setup_logger
from bot.orders import place_limit_order, place_market_order, place_stop_market_order
from bot.validators import (
    ValidationError,
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
    validate_stop_price,
    validate_symbol,
)

load_dotenv()
logger = setup_logger("cli")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="trading_bot",
        description="Binance Futures Testnet – Order Placement CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  Market BUY:
    python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

  Limit SELL:
    python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000

  Stop-Market BUY:
    python cli.py --symbol BTCUSDT --side BUY --type STOP_MARKET --quantity 0.001 --stop-price 68000
        """,
    )

    parser.add_argument(
        "--symbol", required=True,
        help="Trading pair symbol, e.g. BTCUSDT",
    )
    parser.add_argument(
        "--side", required=True,
        choices=["BUY", "SELL"],
        help="Order side: BUY or SELL",
    )
    parser.add_argument(
        "--type", dest="order_type", required=True,
        choices=["MARKET", "LIMIT", "STOP_MARKET"],
        help="Order type: MARKET, LIMIT, or STOP_MARKET",
    )
    parser.add_argument(
        "--quantity", required=True,
        help="Order quantity (e.g. 0.001 for BTC)",
    )
    parser.add_argument(
        "--price",
        help="Limit price — required for LIMIT orders",
    )
    parser.add_argument(
        "--stop-price",
        help="Stop trigger price — required for STOP_MARKET orders",
    )
    parser.add_argument(
        "--api-key",
        default=None,
        help="Binance API key (or set BINANCE_API_KEY env var / .env file)",
    )
    parser.add_argument(
        "--api-secret",
        default=None,
        help="Binance API secret (or set BINANCE_API_SECRET env var / .env file)",
    )
    return parser


def resolve_credentials(args) -> tuple[str, str]:
    api_key = args.api_key or os.getenv("BINANCE_API_KEY", "")
    api_secret = args.api_secret or os.getenv("BINANCE_API_SECRET", "")
    if not api_key or not api_secret:
        print("❌ ERROR: API credentials not provided.")
        print("   Set BINANCE_API_KEY and BINANCE_API_SECRET in a .env file,")
        print("   as environment variables, or pass --api-key / --api-secret flags.")
        sys.exit(1)
    return api_key, api_secret


def main():
    parser = build_parser()
    args = parser.parse_args()

    # ── Validate inputs ─────────────────────────────────────────────────
    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.quantity)

        if order_type == "LIMIT":
            if not args.price:
                parser.error("--price is required for LIMIT orders.")
            price = validate_price(args.price)

        if order_type == "STOP_MARKET":
            if not args.stop_price:
                parser.error("--stop-price is required for STOP_MARKET orders.")
            stop_price = validate_stop_price(args.stop_price)

    except ValidationError as e:
        logger.warning("Validation error: %s", e)
        print(f"⚠️  Validation Error: {e}")
        sys.exit(1)

    # ── Build client ─────────────────────────────────────────────────────
    api_key, api_secret = resolve_credentials(args)
    client = BinanceClient(api_key=api_key, api_secret=api_secret)

    # ── Dispatch ──────────────────────────────────────────────────────────
    try:
        if order_type == "MARKET":
            place_market_order(client, symbol, side, quantity)

        elif order_type == "LIMIT":
            place_limit_order(client, symbol, side, quantity, price)

        elif order_type == "STOP_MARKET":
            place_stop_market_order(client, symbol, side, quantity, stop_price)

    except BinanceClientError:
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n⚠️  Cancelled by user.")
        sys.exit(0)


if __name__ == "__main__":
    main()
