import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from dotenv import load_dotenv

from bot.logging_config import setup_logger

load_dotenv()

logger = setup_logger()


class BinanceFuturesClient:
    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        secret_key = os.getenv("BINANCE_SECRET_KEY")

        if not api_key or not secret_key:
            raise ValueError("API keys not found in environment variables.")

        self.client = Client(api_key, secret_key)
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

        logger.info("Binance Futures Testnet client initialized.")

    def place_market_order(self, symbol: str, side: str, quantity: float):
        try:
            logger.info(f"Placing MARKET order: {symbol} {side} {quantity}")

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

            logger.info(f"Market order response: {response}")
            return response

        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.message}")
            raise

        except BinanceRequestException as e:
            logger.error(f"Binance Request Error: {str(e)}")
            raise

        except Exception as e:
            logger.error(f"Unexpected Error: {str(e)}")
            raise

    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float):
        try:
            logger.info(f"Placing LIMIT order: {symbol} {side} {quantity} @ {price}")

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

            logger.info(f"Limit order response: {response}")
            return response

        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.message}")
            raise

        except BinanceRequestException as e:
            logger.error(f"Binance Request Error: {str(e)}")
            raise

        except Exception as e:
            logger.error(f"Unexpected Error: {str(e)}")
            raise
    def place_stop_limit_order(self, symbol: str, side: str, quantity: float, price: float, stop_price: float):
        try:
            logger.info(
                f"Placing STOP-LIMIT order: {symbol} {side} {quantity} "
                f"Stop: {stop_price} Limit: {price}"
            )

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce="GTC"
            )

            logger.info(f"Stop-Limit order response: {response}")
            return response

        except Exception as e:
            logger.error(f"Stop-Limit order error: {str(e)}")
            raise

