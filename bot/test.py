from binance.um_futures import UMFutures
from dotenv import load_dotenv
import os

load_dotenv()

KEY = os.getenv("BINANCE_API_KEY")
SECRET = os.getenv("BINANCE_SECRET_KEY")

client = UMFutures(
    key=KEY,
    secret=SECRET,
    base_url="https://demo-fapi.binance.com"
)

try:
    order = client.new_order(
        symbol="BTCUSDT",
        side="BUY",
        type="MARKET",
        quantity=0.01
    )
    print("SUCCESS!")
    print(order)
except Exception as e:
    print(f"Error: {e}")