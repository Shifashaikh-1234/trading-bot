# Binance Futures Trading Bot (Testnet / Dry-Run)

## Overview
This project is a CLI-based Python application that simulates placing trades on **Binance Futures (USDT-M)**.  
It is designed with a clean, modular structure and includes proper input validation, logging, and error handling.

The bot supports:
- MARKET and LIMIT orders
- BUY and SELL sides
- CLI-based user input
- Structured logging
- Configurable execution mode (real / dry-run)

---

## Project Structure
trading_bot/
├── bot/
│ ├── cli.py # CLI entry point
│ ├── client.py # Binance client wrapper (for real mode)
│ ├── orders.py # Order placement logic
│ ├── validators.py # Input validation
│ ├── logging_config.py # Logging configuration
│ └── init.py
│
├── logs/
│ └── trading_bot.log # Application logs
│
├── .env # Environment variables
├── requirements.txt
└── README.md


---

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/Shifashaikh-1234/trading-bot.git
cd trading_bot

2. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

Configuration

Create a .env file in the project root:

DRY_RUN=true

DRY_RUN Mode (Important Note)

Due to Binance Futures Testnet API restrictions (region/KYC limitations), this project includes a configurable DRY_RUN mode.

When DRY_RUN=true:

No real Binance API calls are made

Orders are simulated with realistic mock responses

CLI behavior, validation, logging, and error handling remain fully functional

This allows reviewers to evaluate the system architecture and execution flow independently of external API availability.

To enable real testnet execution in the future:

Set DRY_RUN=false

Provide valid Binance Futures Testnet API credentials

Usage
Place a MARKET Order
python3 -m bot.cli \
  --symbol BTCUSDT \
  --side BUY \
  --type MARKET \
  --quantity 0.001

Place a LIMIT Order
python3 -m bot.cli \
  --symbol BTCUSDT \
  --side SELL \
  --type LIMIT \
  --quantity 0.001 \
  --price 52000

Sample Output
✅ Order placed successfully
{
  'orderId': 1770102226,
  'status': 'FILLED',
  'executedQty': '0.001',
  'avgPrice': '50000'
}

Logging

All API requests, responses, and errors are logged to:

logs/trading_bot.log


The log file includes:

MARKET order execution

LIMIT order execution

Execution mode (DRY_RUN)

Error details (if any)

Assumptions & Notes

DRY_RUN mode is enabled by default for portability and reliability

Real Binance Futures Testnet execution is optional and configurable

Withdrawals and real fund transfers are never enabled

The application follows clean separation of concerns and reusable design

Tech Stack

Python 3.x

argparse (CLI)

python-dotenv

Logging module