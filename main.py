
# RBTC AI TRADING BOT
# Gold XAUUSD - Exness
# Initial signal engine - paper testing only

from datetime import datetime

SYMBOL = "XAUUSD"

def calculate_ema(prices, period):
    if len(prices) < period:
        return None

    ema = sum(prices[:period]) / period
    multiplier = 2 / (period + 1)

    for price in prices[period:]:
        ema = (price - ema) * multiplier + ema

    return ema


def analyze_market(prices):
    if len(prices) < 30:
        return "WAIT"

    fast_ema = calculate_ema(prices, 10)
    slow_ema = calculate_ema(prices, 30)

    if fast_ema > slow_ema:
        return "BUY"

    if fast_ema < slow_ema:
        return "SELL"

    return "WAIT"


def main():
    print("================================")
    print("     RBTC AI TRADING BOT")
    print("================================")
    print("Market:", SYMBOL)
    print("Time:", datetime.now())
    print("Mode: PAPER TRADING")

    # Sample prices for demonstration only
    prices = [
        2650, 2652, 2651, 2654, 2656,
        2658, 2660, 2662, 2661, 2665,
        2667, 2669, 2670, 2672, 2675,
        2673, 2676, 2678, 2680, 2682,
        2684, 2685, 2687, 2689, 2690,
        2692, 2694, 2696, 2698, 2700
    ]

    signal = analyze_market(prices)

    print("Trading signal:", signal)
    print("Live orders: DISABLED")
    print("================================")


if __name__ == "__main__":
    main()
    
