
# RBTC AI TRADING - RISK MANAGER

RISK_PERCENT = 1.0
MAX_RISK_PERCENT = 2.0


def calculate_risk(balance, risk_percent=RISK_PERCENT):
    if balance <= 0:
        raise ValueError("Balance must be positive")

    if not 0 < risk_percent <= MAX_RISK_PERCENT:
        raise ValueError("Risk percentage is outside allowed limits")

    return balance * (risk_percent / 100)


def calculate_position_risk(entry, stop_loss, lot_size):
    if lot_size <= 0:
        raise ValueError("Lot size must be positive")

    return abs(entry - stop_loss) * lot_size


def check_trade_risk(balance, risk_amount):
    if balance <= 0 or risk_amount < 0:
        return False

    maximum = balance * MAX_RISK_PERCENT / 100
    return risk_amount <= maximum


if __name__ == "__main__":
    balance = 1000
    risk = calculate_risk(balance)

    print("RBTC RISK MANAGER")
    print("Account balance:", balance)
    print("Planned risk:", risk)
    print("Live trading: DISABLED")
    
