import argparse

from bot.orders import (
    place_market_order,
    place_limit_order
)

from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity
)

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()

try:
    validate_side(args.side)
    validate_order_type(args.type)
    validate_quantity(args.quantity)

    print("\n===== ORDER REQUEST =====")
    print(f"Symbol: {args.symbol}")
    print(f"Side: {args.side}")
    print(f"Type: {args.type}")
    print(f"Quantity: {args.quantity}")

    if args.type == "MARKET":
        response = place_market_order(
            args.symbol,
            args.side,
            args.quantity
        )

    else:
        if args.price is None:
            raise ValueError(
                "Price is required for LIMIT orders"
            )

        response = place_limit_order(
            args.symbol,
            args.side,
            args.quantity,
            args.price
        )

    print("\n===== ORDER RESPONSE =====")
    print("Order ID:", response["orderId"])
    print("Status:", response["status"])
    print("Executed Qty:", response.get("executedQty", "N/A"))
    print("Price:", response.get("price", "N/A"))

    print("\n✓ Order placed successfully")

except Exception as e:
    print("\n✗ Order failed")
    print(e)