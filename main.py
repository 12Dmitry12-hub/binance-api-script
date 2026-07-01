import requests
from config import BINANCE_API_URL
import database as db


def get_price(symbol: str) -> float:
    """Получить текущую цену пары"""
    resp = requests.get(
        f"{BINANCE_API_URL}/ticker/price",
        params={"symbol": symbol.upper()},
        timeout=10
    )
    resp.raise_for_status()
    return float(resp.json()["price"])


def get_top_coins(limit: int = 10) -> list:
    """Получить топ монет по объёму торгов"""
    resp = requests.get(
        f"{BINANCE_API_URL}/ticker/24hr",
        timeout=10
    )
    resp.raise_for_status()
    coins = resp.json()
    
    # Фильтруем только USDT пары
    usdt_coins = [c for c in coins if c["symbol"].endswith("USDT")]
    
    # Сортируем по объёму
    sorted_coins = sorted(
        usdt_coins,
        key=lambda x: float(x["quoteVolume"]),
        reverse=True
    )[:limit]
    
    return [
        {
            "symbol": c["symbol"],
            "price": float(c["lastPrice"]),
            "volume": float(c["quoteVolume"]),
            "change_24h": float(c["priceChangePercent"])
        }
        for c in sorted_coins
    ]


def get_klines(symbol: str, interval: str = "1h", limit: int = 24) -> list:
    """Получить историю цен (свечи)"""
    resp = requests.get(
        f"{BINANCE_API_URL}/klines",
        params={"symbol": symbol.upper(), "interval": interval, "limit": limit},
        timeout=10
    )
    resp.raise_for_status()
    return [
        {
            "open_time": k[0],
            "open": float(k[1]),
            "high": float(k[2]),
            "low": float(k[3]),
            "close": float(k[4]),
            "volume": float(k[5])
        }
        for k in resp.json()
    ]


def main():
    db.init_db()
    
    print("=" * 50)
    print("BINANCE API SCRIPT")
    print("=" * 50)
    
    # 1. Текущая цена
    symbol = "BTCUSDT"
    price = get_price(symbol)
    db.save_price(symbol, price)
    print(f"\n💰 {symbol}: ${price:,.2f}")
    
    # 2. Топ-10 монет
    print("\n📊 Топ-10 монет по объёму:")
    print(f"{'Монета':<12} {'Цена':>12} {'Объём (USDT)':>18} {'Изм. 24ч':>10}")
    print("-" * 55)
    
    top = get_top_coins(10)
    db.save_top_coins(top)
    
    for coin in top:
        change = coin['change_24h']
        emoji = "📈" if change > 0 else "📉"
        print(
            f"{coin['symbol']:<12} "
            f"${coin['price']:>11,.4f} "
            f"${coin['volume']:>17,.0f} "
            f"{emoji}{change:>+8.2f}%"
        )
    
    # 3. История цен BTC за 24 часа
    print(f"\n📈 История BTC за последние 24 часа:")
    klines = get_klines("BTCUSDT", "1h", 5)
    for k in klines:
        print(f"  Open: ${k['open']:,.2f} → Close: ${k['close']:,.2f} | Vol: {k['volume']:,.2f}")


if __name__ == "__main__":
    main()