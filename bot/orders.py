import logging
from binance.client import Client
# from binance.exceptions import BinanceAPIException

def place_order(client:Client, symbol, side, order_type, quantity, price=None):
    try:
        logging.info(f"Placing order: {symbol} {side} {order_type} {quantity} {price}")

        if order_type == "MARKET":
            order = client.create_test_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
        else:
            order = client.create_test_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=str(price),
                timeInForce="GTC"
            )

        logging.info(f"Order response: {order}")
        return order

    # except BinanceAPIException as e:
    #     logging.error(f"Binance API error: {e}")
    #     raise

    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        raise