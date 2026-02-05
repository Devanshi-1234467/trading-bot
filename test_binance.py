from binance.client import Client
import os

api_key = os.getenv('BINANCE_API_KEY')
api_secret = os.getenv('BINANCE_API_SECRET')

if not api_key or not api_secret:
    print("Keys not set!")
else:
    client = Client(api_key, api_secret, testnet=True)
    try:
        account = client.futures_account()
        print("Connection successful! Balance:", account['totalWalletBalance'])
    except Exception as e:
        print("Connection failed:", e)