# Trading Bot – Binance Futures Testnet

A simple Python bot to place MARKET and LIMIT orders on Binance Futures Testnet using REST API.

## Setup

1. Install Python 3.8+
2. Install dependencies: `pip install -r requirements.txt`
3. Get API keys from [Binance Futures Testnet](https://testnet.binancefuture.com/)
4. Fund your testnet wallet using the faucet on the same site

## Usage

```bash
# MARKET BUY order
python cli.py --api-key YOUR_API_KEY --api-secret YOUR_API_SECRET \
    --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

# LIMIT SELL order
python cli.py --api-key YOUR_API_KEY --api-secret YOUR_API_SECRET \
    --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 25000
## Testing
Both MARKET and LIMIT orders were successfully placed on Binance Futures Testnet. 
See `logs/trading_bot.log` for complete API request/response details.