
# RBTC AI TRADING
# MetaTrader 5 connection module
# Live trading disabled

class MT5Connector:

    def __init__(self):
        self.connected = False

    def connect(self):
        try:
            import MetaTrader5 as mt5

            if not mt5.initialize():
                print("MT5 initialization failed")
                return False

            self.connected = True
            print("MT5 connection successful")
            return True

        except ImportError:
            print("Install MetaTrader5 package first")
            return False

    def get_account_info(self):
        if not self.connected:
            return None

        import MetaTrader5 as mt5
        return mt5.account_info()

    def disconnect(self):
        try:
            import MetaTrader5 as mt5
            mt5.shutdown()
        finally:
            self.connected = False
            print("MT5 disconnected")


if __name__ == "__main__":
    connector = MT5Connector()
    print("RBTC MT5 connector ready")
    print("Live trading: DISABLED")
    
