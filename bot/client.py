import requests
import hashlib
import hmac
import time
import logging
from urllib.parse import urlencode

logger = logging.getLogger(__name__)

class BinanceFuturesClient:
   
    BASE_URL = "https://testnet.binancefuture.com"
    API_URL = f"{BASE_URL}/fapi/v1"
    
    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
            'X-MBX-APIKEY': api_key,
            'Content-Type': 'application/json'
        })
        logger.info("Binance Futures Testnet client initialized.")

    def _generate_signature(self, params: dict) -> str:
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        return signature

    def _request(self, method: str, endpoint: str, signed: bool = False, params: dict = None):
        url = f"{self.API_URL}{endpoint}"
        headers = self.session.headers.copy()

        if signed:
            if params is None:
                params = {}
            params['timestamp'] = int(time.time() * 1000)
            params['recvWindow'] = 5000
            params['signature'] = self._generate_signature(params)

        try:
            logger.debug(f"Making {method} request to {url} with params: {params}")
            
            if method.upper() == 'GET':
                resp = self.session.get(url, params=params, headers=headers)
            elif method.upper() == 'POST':
                resp = self.session.post(url, params=params, headers=headers)
            else:
                raise ValueError(f"Unsupported method: {method}")

            logger.debug(f"Response status: {resp.status_code}")
            logger.debug(f"Response body: {resp.text}")
            
            resp.raise_for_status()
            return resp.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"API request failed: {e}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"Response: {e.response.text}")
            raise

    def get_account_balance(self, asset='USDT'):
        """Get wallet balance for a given asset."""
        try:
            
            data = self._request('GET', '/account', signed=True)
            
            
            if 'assets' in data:
                for bal in data.get('assets', []):
                    if bal['asset'] == asset:
                        return float(bal.get('walletBalance', 0))
            
            
            if 'totalWalletBalance' in data:
                return float(data.get('totalWalletBalance', 0))
            
            logger.warning(f"Could not find {asset} balance in response: {data}")
            return 0.0
        except Exception as e:
            logger.error(f"Failed to get balance: {e}")
            
            return 0.0

    def place_order(self, symbol: str, side: str, order_type: str,
                    quantity: float, price: float = None):
        """Place a market or limit order."""
        params = {
            'symbol': symbol.upper(),
            'side': side.upper(),
            'type': order_type.upper(),
            'quantity': quantity,
        }
        
        if order_type.upper() == 'LIMIT':
            if price is None:
                raise ValueError("Price required for LIMIT order")
            params['price'] = price
            params['timeInForce'] = 'GTC'

        logger.info(f"Placing order with params: {params}")
        return self._request('POST', '/order', signed=True, params=params)