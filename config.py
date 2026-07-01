import os
from dotenv import load_dotenv

load_dotenv()

# Binance API (публичные эндпоинты не требуют ключа)
BINANCE_API_URL = "https://api.binance.com/api/v3"

# База данных
DB_PATH = os.getenv("DB_PATH", "binance_data.db")