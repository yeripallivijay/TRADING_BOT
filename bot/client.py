import os
import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from dotenv import load_dotenv

load_dotenv()

class BinanceClient:
    BASE_URL = "https://demo-fapi.binance.com"

    def __init__(self):
        self.api_key = os.getenv("API_KEY")
        self.api_secret = os.getenv("API_SECRET")

        if not self.api_key or not self.api_secret:
            raise ValueError("API_KEY or API_SECRET missing")

    def _sign(self, params):
        query_string = urlencode(params)
        return hmac.new(
            self.api_secret.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()

    """
    THIS replaces futures_create_order
    """
    def futures_create_order(self, symbol, side, type, quantity, price=None, timeInForce=None):
        endpoint = "/fapi/v1/order"

        params = {
            "symbol": symbol,
            "side": side,
            "type": type,
            "quantity": str(quantity),
            "timestamp": int(time.time() * 1000)
        }

        if type == "LIMIT":
            params["price"] = str(price)
            params["timeInForce"] = "GTC"

        params["signature"] = self._sign(params)

        headers = {
            "X-MBX-APIKEY": self.api_key
        }

        response = requests.post(
            self.BASE_URL + endpoint,
            headers=headers,
            params=params
        )

        return response.json()

    """
    keep same interface
    """
    def get_client(self):
        return self