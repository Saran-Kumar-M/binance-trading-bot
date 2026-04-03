# Binance Futures Testnet Trading Bot

A Python CLI application to place Market and Limit orders on Binance Futures Testnet (USDT-M) with structured logging and clean error handling.

---

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance API client wrapper
│   ├── orders.py          # Order placement logic and output formatting
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Structured logging setup
├── cli.py                 # CLI entry point
├── .env.example           # Environment variable template
├── requirements.txt
└── README.md
```

---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/binance-trading-bot.git
cd binance-trading-bot
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up environment variables

```bash
cp .env.example .env
```

Edit `.env` and add your Binance Futures Testnet API credentials:

```
BINANCE_API_KEY=your_api_key_here
BINANCE_SECRET_KEY=your_secret_key_here
```

Get your API keys from: https://testnet.binancefuture.com → Account → API Management

---

## How to Run

### Place a MARKET BUY order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Place a MARKET SELL order

```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.01
```

### Place a LIMIT BUY order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.01 --price 80000
```

### Place a LIMIT SELL order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 90000
```

---

## Example Output

```
==================================================
📋 ORDER REQUEST SUMMARY
==================================================
  Symbol     : BTCUSDT
  Side       : BUY
  Type       : MARKET
  Quantity   : 0.01
==================================================
2026-04-03 10:00:00 | INFO     | client | Placing MARKET BUY order | symbol=BTCUSDT qty=0.01

==================================================
✅ ORDER RESPONSE
==================================================
  Order ID       : 123456789
  Status         : FILLED
  Executed Qty   : 0.01
  Avg Price      : 83500.00
  Symbol         : BTCUSDT
  Side           : BUY
  Type           : MARKET
==================================================
🎉 Order placed successfully!
```

---

## Logging

Logs are saved to `logs/trading_bot_YYYYMMDD.log`. Each log entry includes:
- Timestamp
- Log level
- Module name
- Full request parameters (excluding signature)
- Full API response
- Any errors with details

---

## Assumptions

- Uses Binance Futures Testnet only (base URL: `https://testnet.binancefuture.com`)
- LIMIT orders use `timeInForce=GTC` (Good Till Cancelled) by default
- API credentials are loaded from `.env` file
- Logs rotate daily by date
- Quantity and price must be positive numbers
- Symbol is automatically uppercased

---

## Requirements

- Python 3.x
- requests
- python-dotenv
