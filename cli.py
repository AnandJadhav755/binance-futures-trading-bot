
import argparse
import sys
from bot.logging_config import setup_logging
from bot.client import BinanceFuturesClient
from bot.orders import place_order

def main():
    logger = setup_logging()
    logger.info("Starting trading bot CLI")

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--api-key", required=True, help="Binance API Key")
    parser.add_argument("--api-secret", required=True, help="Binance API Secret")
    parser.add_argument("--symbol", required=True, help="Trading pair, e.g., BTCUSDT")
    parser.add_argument("--side", required=True, choices=['BUY', 'SELL'])
    parser.add_argument("--type", required=True, choices=['MARKET', 'LIMIT'])
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    if args.type == 'LIMIT' and args.price is None:
        logger.error("Price is required for LIMIT orders.")
        sys.exit(1)

    try:
        client = BinanceFuturesClient(args.api_key, args.api_secret)
        balance = client.get_account_balance()
        logger.info(f"Connected. USDT balance: {balance}")

        order = place_order(client, args.symbol, args.side, args.type,
                            args.quantity, args.price)
        logger.info("Order placed successfully.")
    except Exception as e:
        logger.error(f"Failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()