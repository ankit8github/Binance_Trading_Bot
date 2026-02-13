import typer

from bot import client
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    ValidationError
)
from bot.orders import OrderService
from bot.logging_config import setup_logger

app = typer.Typer()
logger = setup_logger()


@app.command()
def place_order(
    symbol: str = typer.Option(..., help="Trading symbol (e.g., BTCUSDT)"),
    side: str = typer.Option(..., help="Order side (BUY or SELL)"),
    order_type: str = typer.Option(..., help="Order type (MARKET, LIMIT, STOP)"),
    quantity: float = typer.Option(..., help="Order quantity"),
    price: float = typer.Option(None, help="Price (required for LIMIT and STOP orders)"),
    stop_price: float = typer.Option(None, help="Stop price (required for STOP orders)")
):
    """
    Place a trading order on Binance Futures Testnet.
    """

    try:
        # -------------------------
        # Validation Layer
        # -------------------------
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)
        price = validate_price(order_type, price)

        if order_type == "STOP":
            if stop_price is None:
                raise ValidationError("Stop price is required for STOP orders.")
            if stop_price <= 0:
                raise ValidationError("Stop price must be greater than 0.")

        # -------------------------
        # Print Order Request
        # -------------------------
        print("\n===== ORDER REQUEST =====")
        print(f"Symbol       : {symbol}")
        print(f"Side         : {side}")
        print(f"Type         : {order_type}")
        print(f"Quantity     : {quantity}")
        print(f"Price        : {price}")
        print(f"Stop Price   : {stop_price}")
        print("=========================\n")

        # -------------------------
        # Create Order
        # -------------------------
        service = OrderService()
        response = service.create_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
            stop_price=stop_price
        )

        # -------------------------
        # Print Order Response
        # -------------------------
        print("===== ORDER RESPONSE =====")
        print(f"Order ID       : {response['orderId']}")
        print(f"Status         : {response['status']}")
        print(f"Executed Qty   : {response['executedQty']}")
        print(f"Avg Price      : {response['avgPrice']}")
        print("===========================\n")

        print("✅ Order placed successfully!")

    except ValidationError as e:
        logger.error(f"Validation Error: {str(e)}")
        print(f"\n❌ Validation Error: {str(e)}")

    except Exception as e:
        logger.error(f"Order Failed: {str(e)}")
        print(f"\n❌ Order Failed: {str(e)}")


if __name__ == "__main__":
    app()