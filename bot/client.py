import os
from binance.client import Client
from dotenv import load_dotenv, find_dotenv
from .logging_config import setup_logger

load_dotenv(find_dotenv())
logger = setup_logger()

def get_client():
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        raise ValueError("API keys not loaded from .env")

    client = Client(api_key, api_secret)

    # ✅ Correct Futures Testnet endpoints
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
    client.FUTURES_DATA_URL = "https://testnet.binancefuture.com/fapi"

    logger.info("Binance Futures Testnet client initialized")
    return client
