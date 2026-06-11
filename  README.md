# Binance Futures Testnet Trading Bot

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- CLI using argparse
- Logging
- Validation
- Error handling

## Installation

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file:

```env
API_KEY=your_api_key
API_SECRET=your_api_secret
```

## Example Usage

### Market Order

```bash
python3 cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Limit Order

```bash
python3 cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 150000
```

## Project Structure

trading_bot/
├── bot/
├── logs/
├── cli.py
├── requirements.txt
├── README.md
├── .env

## Assumptions

- User has a Binance Futures Testnet account.
- API credentials are stored in `.env`.
## Project Structure

Trading_bot/
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
├── logs/
│   └── trading.log
├── cli.py
├── requirements.txt
├── README.md
└── .env