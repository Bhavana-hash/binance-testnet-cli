import os
from binance.client import Client
from dotenv import load_dotenv
import time

load_dotenv()

def get_client() -> Client:
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        raise Exception("API keys not found in .env file")
    
    # Add initial_receive_window to handle slight delays
    client = Client(
        api_key,
        api_secret,
        testnet=True  # This tells the library to use testnet endpoints
    )
    
    # Fix for the Timestamp error:
    client.timestamp_offset = client.get_server_time()['serverTime'] - int(time.time() * 1000)
    
    return client