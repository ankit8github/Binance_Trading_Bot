
# Binance Futures Testnet Trading Bot (USDT-M)

## 📖 Overview

This project is a simplified trading bot built in **Python 3.x** that places orders on **Binance Futures Testnet (USDT-M)**.

The application demonstrates clean architecture, API integration, structured logging, and proper error handling.

### Features

- MARKET orders
- LIMIT orders
- STOP-LIMIT orders (Bonus Feature)
- BUY and SELL sides supported
- CLI-based input using Typer
- Structured logging to file
- Validation and exception handling
- Clean layered architecture

---

## 🏗 Project Structure

```

trading_bot/
│
├── bot/
│   ├── client.py          # Binance API wrapper
│   ├── orders.py          # Order service layer
│   ├── validators.py      # Input validation
│   ├── logging_config.py  # Logging setup
│
├── logs/
│
├── cli.py
├── requirements.txt
└── README.md

````

---

## Setup Instructions

### Clone the repository

```bash
git clone <your-repo-url>
cd trading_bot
````

### Create Virtual Environment

```bash
python -m venv venv
```

Activate:

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file in the root directory:

```
BINANCE_API_KEY=your_api_key
BINANCE_SECRET_KEY=your_secret_key
```

Make sure you are using the Binance Futures Testnet:

```
https://testnet.binancefuture.com
```
---

## Usage
# Running the Application (Windows PowerShell)

## Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.003
```

**Description:**
Executes immediately at current market price.

**Use When:**
You want instant entry without specifying price.

## Limit Order

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type LIMIT --quantity 0.003 --price 76000
```

**Description:**
Executes only at your specified price or better.

**Rule (BUY LIMIT):**

```
Executes when market price ≤ limit price
```

**Example (BTC ≈ 75,000):**

* LIMIT @ 74,000 → waits
* LIMIT @ 76,000 → fills instantly

---

## Stop-Limit Order

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type STOP --quantity 0.003 --price 78000 --stop-price 77000
```

**Description:**
Conditional order that triggers a LIMIT order when stop price is reached.

**Rules (BUY STOP):**

```
stop-price > current price
limit-price ≥ stop-price
```

**Flow:**

```
Trigger Price Hit → Limit Order Placed
```
## ⚠️ Important Notes

* Trading pair is **BTCUSDT (USDT, not INR)**
* Minimum order value must be ≥ 100 USDT
* STOP orders generate an `algoId` first
* A normal `orderId` is created only after trigger

## Output

The CLI prints:

* Order request summary
* Order response details:

  * `orderId`
  * `status`
  * `executedQty`
  * `avgPrice`
* Success or failure message

---

## Logging

All API requests, responses, and errors are logged to:

```
logs/trading_bot.log
```

Log files include:

* One MARKET order example
* One LIMIT order example
* One STOP-LIMIT order example (if tested)

---

## Assumptions

Only USDT-M futures symbols are supported.
Binance minimum notional rules apply.
Testnet account must have sufficient USDT balance.
API keys must have Futures trading permissions enabled.
STOP-LIMIT orders require both price and stop-price.

---

## Design Highlights

* Clean layered architecture
* Separation of CLI and API layers
* Centralized validation logic
* Production-style rotating file logging
* Structured error handling
* Modular and reusable code design

```