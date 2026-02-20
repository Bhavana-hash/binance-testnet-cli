# Trading Bot

## Overview

This is a small command-line trading bot that places orders via the Binance Futures API. It provides a simple CLI entrypoint to configure and submit orders using client functions in the `bot` package.

Key code locations:
- `cli.py` — CLI entrypoint for placing orders.
- `bot/client.py` — Binance client creation and configuration.
- `bot/orders.py` — Order placement logic.
- `bot/validator.py` — Input validators for side, type, quantity, and price.
- `bot/loggin_config.py` — Logging configuration.

## Requirements

- Python 3.8+ (tested with Python 3.13)
- Dependencies are listed in [requirements.txt](requirements.txt). Install them with pip.

## Installation

1. Create and activate a virtual environment (recommended):

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

The bot requires Binance API credentials. The code expects you to provide these securely via environment variables.

Set the following environment variables before running the CLI:

- `BINANCE_API_KEY`
- `BINANCE_API_SECRET`

Example (PowerShell):

```powershell
$env:BINANCE_API_KEY = "your_api_key"
$env:BINANCE_API_SECRET = "your_api_secret"
```

If you want to use Binance testnet, ensure `bot/client.py` is configured to use the testnet endpoint and that your API key has testnet permissions.

## Usage

Run the CLI from the project root (the directory containing `cli.py`):

```bash
py cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 40000
```

Available CLI flags (as implemented in `cli.py`):
- `--symbol` (required)
- `--side` (required) — e.g., BUY or SELL
- `--type` (required) — e.g., MARKET or LIMIT
- `--quantity` (required) — numeric
- `--price` — required for LIMIT orders

Example MARKET order:

```bash
py cli.py --symbol BNBBTC --side BUY --type MARKET --quantity 100
```

## Logging

Logs are written to `trading_bot.log` per the configuration in `bot/loggin_config.py`.

If you encounter logging formatting errors, verify that `setup_logging()` in `bot/loggin_config.py` uses a valid format string.

## Troubleshooting

- `APIError(code=-2015): Invalid API-key, IP, or permissions for action` — indicates invalid API credentials or missing permissions. Verify your API key/secret and whether the key is allowed to access futures and the correct IP (if IP restrictions are enabled).
- If you prefer not to call the live Binance API during development, replace the client in `bot/client.py` with a mock or use testnet credentials.

## Contributing

This project is a small personal utility; contributions should follow these steps:

1. Fork and create a branch for your change.
2. Update or add tests if applicable.
3. Open a pull request with a clear description of the change.

## License

No license file is included. Add an appropriate `LICENSE` file if you plan to share or publish the project.
