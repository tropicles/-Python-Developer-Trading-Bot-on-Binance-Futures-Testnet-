from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
import logging

logger = logging.getLogger("trading_bot")

class BinanceFuturesClient:
    def __init__(self, api_key: str, api_secret: str):
        
        self.client = Client(api_key, api_secret, testnet=True)
        logger.info("Successfully initialized Binance Futures Testnet Client")

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
        try:
            params = {
                'symbol': symbol,
                'side': side,
                'type': order_type,
                'quantity': quantity
            }
            
            
            if order_type == 'LIMIT':
                params['price'] = price
                params['timeInForce'] = 'GTC' 

            logger.info(f"Sending order request API call: {params}")
            
            response = self.client.futures_create_order(**params)
            
            logger.info(f"API Success - Order ID: {response.get('orderId')}, Status: {response.get('status')}")
            return response

        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.status_code} - {e.message}")
        except BinanceRequestException as e:
            logger.error(f"Network/Request Error: {e}")
        except Exception as e:
            logger.error(f"Unexpected System Error: {e}")
        
        return None