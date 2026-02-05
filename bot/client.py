import os
import time
import hmac
import hashlib
import logging
import requests
from urllib.parse import urlencode
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)

BASE_URL = "https://testnet.binancefuture.com"

class BinanceFuturesRESTClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")

        if not self.api_key or not self.api_secret:
            raise ValueError("API key/secret not found")

    def _sign_params(self, params: dict) -> dict:
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()
        params["signature"] = signature
        return params

    def place_order(self, params: dict):
        endpoint = "/fapi/v1/order"
        url = BASE_URL + endpoint

        params["timestamp"] = int(time.time() * 1000)
        signed_params = self._sign_params(params)

        headers = {
            "X-MBX-APIKEY": self.api_key
        }

        logger.info(f"REQUEST: {signed_params}")

        response = requests.post(url, headers=headers, params=signed_params)

        logger.info(f"RESPONSE [{response.status_code}]: {response.text}")

        if response.status_code != 200:
            raise Exception(response.text)

        return response.json()



