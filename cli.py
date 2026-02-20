import argparse
import logging

from bot.client import get_client
from bot.orders import place_order
from bot.validator import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.loggin_config import setup_logging
from binance.client import Client

def main():
    setup_logging()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)

        print("\n--- Order Request Summary ---")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        if order_type == "LIMIT":
            print(f"Price: {price}")

        client = get_client()

        # # place a test market buy order, to place an actual order use the create_order function
        # order = client.create_test_order(
        #     symbol='BNBBTC',
        #     side=Client.SIDE_BUY,
        #     type=Client.ORDER_TYPE_MARKET,
        #     quantity=100)

        order = place_order(
            client,
            symbol=args.symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )

        # print("\n--- Order Response ---")
        # print(f"Order ID: {order.get('orderId')}")
        # print(f"Status: {order.get('status')}")
        # print(f"Executed Qty: {order.get('executedQty')}")
        # print(f"Avg Price: {order.get('avgPrice', 'N/A')}")

        print("\n✅ Order placed successfully!")

    except Exception as e:
        print(f"\n❌ Error: {e}")
        logging.error(f"CLI error: {e}")


if __name__ == "__main__":
    main()