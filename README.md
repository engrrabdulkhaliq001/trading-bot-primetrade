# 🤖 Binance Futures Testnet Trading Bot

A clean, structured Python CLI application for placing orders on **Binance Futures Testnet (USDT-M)**. Built as part of the PrimetradeAI internship application.

---

## 📁 Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance REST API client (auth, signing, HTTP)
│   ├── orders.py          # Order placement logic (MARKET, LIMIT, STOP_MARKET)
│   ├── validators.py      # Input validation helpers
│   └── logging_config.py  # Structured logging (file + console)
├── logs/
│   └── trading_bot_YYYYMMDD.log   # Auto-created on first run
├── cli.py                 # CLI entry point (argparse)
├── .env.example           # Credentials template
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup

### 1. Get Testnet API Credentials

1. Go to [https://testnet.binancefuture.com](https://testnet.binancefuture.com)
2. Log in with your GitHub account
3. Navigate to **API Key** section
4. Generate a new API key & secret — copy both immediately

### 2. Clone & Install

```bash
git clone https://github.com/YOUR_USERNAME/trading-bot-primetrade.git
cd trading-bot-primetrade

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

### 3. Configure Credentials

```bash
cp .env.example .env
```

Edit `.env` and fill in your keys:

```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_api_secret_here
```

> ⚠️ Never commit your `.env` file. It's in `.gitignore` by default.

---

## 🚀 How to Run

### Market Order — BUY

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

**Output:**
```
==================================================
         ORDER REQUEST SUMMARY
==================================================
  Symbol     : BTCUSDT
  Side       : BUY
  Type       : MARKET
  Quantity   : 0.001
==================================================

📋 ORDER RESPONSE:
  Order ID      : 4074832
  Status        : FILLED
  Symbol        : BTCUSDT
  Side          : BUY
  Type          : MARKET
  Orig Qty      : 0.001
  Executed Qty  : 0.001
  Avg Price     : 84312.50
  Time in Force : GTC

✅ MARKET order placed successfully!
```

---

### Limit Order — SELL

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 87000
```

---

### Stop-Market Order (Bonus) — BUY

```bash
python cli.py --symbol BTCUSDT --side BUY --type STOP_MARKET --quantity 0.001 --stop-price 82000
```

---

### Pass Credentials via Flags (optional)

```bash
python cli.py \
  --symbol ETHUSDT \
  --side BUY \
  --type MARKET \
  --quantity 0.01 \
  --api-key YOUR_KEY \
  --api-secret YOUR_SECRET
```

---

## 📋 CLI Reference

| Argument | Required | Description |
|---|---|---|
| `--symbol` | ✅ | Trading pair, e.g. `BTCUSDT` |
| `--side` | ✅ | `BUY` or `SELL` |
| `--type` | ✅ | `MARKET`, `LIMIT`, or `STOP_MARKET` |
| `--quantity` | ✅ | Order size (e.g. `0.001`) |
| `--price` | For LIMIT | Limit price |
| `--stop-price` | For STOP_MARKET | Stop trigger price |
| `--api-key` | Optional | Override `.env` key |
| `--api-secret` | Optional | Override `.env` secret |

---

## 🪵 Logging

Logs are written to `logs/trading_bot_YYYYMMDD.log` automatically.

- **File**: `DEBUG` level — full request params, response body, errors
- **Console**: `INFO` level — clean success/failure messages only

Log format:
```
2025-04-21 10:15:32 | DEBUG | client | REQUEST POST /fapi/v1/order | params={...}
2025-04-21 10:15:33 | INFO  | orders | MARKET order placed successfully | orderId=4074832 status=FILLED
```

---

## 🛡️ Error Handling

| Scenario | Behaviour |
|---|---|
| Invalid symbol/side/type | `ValidationError` with clear message, exit code 1 |
| Invalid quantity / price | `ValidationError` with clear message, exit code 1 |
| Missing price for LIMIT | `argparse` error with usage hint |
| API error (e.g. -2019) | `BinanceClientError` logged + printed, exit code 1 |
| Network timeout | Error logged + printed, exit code 1 |
| Missing credentials | Clear instructions printed, exit code 1 |

---

## ✅ Order Types Supported

| Type | Description |
|---|---|
| `MARKET` | Executes immediately at best available price |
| `LIMIT` | GTC order at specified price |
| `STOP_MARKET` | *(Bonus)* Triggers market order when stop price is hit |

---

## 📌 Assumptions

- All orders use **USDT-M perpetual futures** on the testnet
- LIMIT orders default to `timeInForce=GTC` (Good Till Cancelled)
- Quantity precision must match Binance symbol rules (e.g. 3 decimal places for BTC)
- Testnet balances are virtual — no real funds involved

---

## 🔧 Dependencies

```
requests>=2.31.0
python-dotenv>=1.0.0
```

No third-party Binance SDK used — all API calls are direct REST via `requests` with HMAC-SHA256 signing.

---

## 👤 Author

**Abdul Khaliq**  
Junior AI/ML Engineer  
GitHub: [github.com/engrrabdulkhaliq001](https://github.com/engrrabdulkhaliq001)  
Portfolio: [myportfolio-abdulkhaliq.vercel.app](https://myportfolio-abdulkhaliq.vercel.app)
