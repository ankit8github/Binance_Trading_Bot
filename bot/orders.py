from bot.client import BinanceFuturesClient
from bot.logging_config import setup_logger

logger = setup_logger()


class OrderService:
    def __init__(self):
        self.client = BinanceFuturesClient()

    def create_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float = None,
        stop_price: float = None
    ):
        logger.info(
            f"Creating order | Symbol: {symbol} | Side: {side} | "
            f"Type: {order_type} | Quantity: {quantity} | Price: {price}"
        )

        if order_type == "MARKET":
            response = self.client.place_market_order(
                symbol=symbol,
                side=side,
                quantity=quantity
            )

        elif order_type == "LIMIT":
            response = self.client.place_limit_order(
                symbol=symbol,
                side=side,
                quantity=quantity,
                price=price
            )
        elif order_type == "STOP":
            response = self.client.place_stop_limit_order(
                symbol=symbol,
                side=side,
                quantity=quantity,
                price=price,
                stop_price=stop_price
          )


        else:
            raise ValueError("Unsupported order type.")

        # Extract important response fields
        formatted_response = {
            "orderId": response.get("orderId"),
            "status": response.get("status"),
            "executedQty": response.get("executedQty"),
            "avgPrice": response.get("avgPrice")
        }

        logger.info(f"Formatted order response: {formatted_response}")

        return formatted_response
