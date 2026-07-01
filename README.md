# Binance API Script

Python script for fetching real-time cryptocurrency data from Binance.

## 🛠️ Features

- 💰 Get current price of any trading pair
- 📊 Top-10 coins by trading volume
- 📈 Price history (candlestick data)
- 💾 Save data to SQLite database

## ⚙️ Tech Stack

Python, requests, SQLite, python-dotenv

## 🚀 Usage

```bash
git clone https://github.com/12Dmitry12-hub/binance-api-script.git
cd binance-api-script
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 main.py
```

## 📊 Example Output

```
💰 BTCUSDT: $58,714.01

📊 Top-10 coins by volume:
BTCUSDT    $58,714.01   $1,268,279,653   -0.87%
ETHUSDT    $1,575.33    $387,729,311     -0.32%
...
```
