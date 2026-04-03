import hashlib
import hmac
import time
from typing import Any, Dict, Optional
from urllib.parse import urlencode

import requests

from bot.logging_config import setup_logger

BASE_URL = "https://demo-fapi.binance.com"
logger = setup_logger("client")


class BinanceClient:
    def __init__(self, api_key: str, secret_key: str):
        self.api_key = api_key
        self.secret_key = secret_key
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key
        })

    def _sign(self, params: Dict[str, Any]) -> str:
        params["timestamp"] = int(time.time() * 1000)
        query_string = urlencode(params)
        signature = hmac.new(
            self.secret_key.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()
        return query_string + "&signature=" + signature

    def _post(self, endpoint: str, params: Dict[str, Any]) -> Dict[str, Any]:
        signed_query = self._sign(params)
        url = f"{BASE_URL}{endpoint}"
        logger.debug(f"POST {url} | params: {list(params.keys())}")
        try:
            response = self.session.post(url, data=signed_query, timeout=10)
            logger.debug(f"Response [{response.status_code}]: {response.text}")
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            logger.error(f"HTTP error: {e} | Response: {response.text}")
            raise
        except requests.exceptions.ConnectionError:
            logger.error("Network error: Could not connect to Binance Testnet.")
            raise
        except requests.exceptions.Timeout:
            logger.error("Request timed out.")
            raise

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None
    ) -> Dict[str, Any]:
        params: Dict[str, Any] = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }
        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        logger.info(f"Placing {order_type} {side} order | symbol={symbol} qty={quantity}" +
                    (f" price={price}" if price else ""))
        return self._post("/fapi/v1/order", params)