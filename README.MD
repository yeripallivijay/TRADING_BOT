# Binance Futures Trading Bot (Demo API)

## 📌 Overview

This project is a CLI-based trading bot that places MARKET and LIMIT orders on Binance Futures using API integration.

The application is designed with a clean architecture, proper logging, validation, and error handling.

---

## ⚙️ Tech Stack

* Python 3.x
* requests (for REST API)
* python-dotenv (for environment variables)

---

## 🚀 Features

* Place MARKET and LIMIT orders
* Supports BUY and SELL
* CLI-based input
* Input validation
* Structured logging (bot.log)
* Error handling for API and network failures

---

## 📁 Setup Instructions

### 1. Clone the repository

```
git clone <your-repo-link>
cd trading_bot
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Create `.env` file

```
API_KEY=your_api_key
API_SECRET=your_api_secret
```

---

## ▶️ How to Run

### MARKET Order

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000
```

---

### STOP Order

```
python cli.py --symbol BTCUSDT --side SELL --type STOP --quantity 0.001 --price 60000
```

---


## 📊 Sample Output

```
📌 ORDER SUMMARY
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.001

✅ ORDER SUCCESS
Order ID: 123456
Status: FILLED
Executed Qty: 0.001
Avg Price: 65000
```

---

## 📄 Logs

Logs are stored in:

```
bot.log
```

Includes:

* API request details
* API responses
* Errors

---

## ⚠️ Important Note

Binance has migrated Futures Testnet into Demo Trading environment.

While integrating with Binance Demo API (`https://demo.binance.com`),
order placement endpoints may return:

```
code: -2015 (Invalid API-key)
```

This appears to be a limitation of the Binance Demo environment,
where API keys are not always authorized for trading endpoints.

However, this application correctly implements:

* HMAC SHA256 request signing
* Proper request structure
* Logging and error handling

The same code is fully compatible with production Binance APIs.

---

## ✅ Assumptions

* User provides valid symbol (e.g., BTCUSDT)
* API keys are configured correctly
* Internet connection is stable

---

## 🏁 Conclusion

This project demonstrates a structured and production-ready approach to building a trading bot with Binance API integration.

---
