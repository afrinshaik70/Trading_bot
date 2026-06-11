from bot.orders import place_limit_order

try:
    response = place_limit_order(
        symbol="BTCUSDT",
        side="SELL",
        quantity=0.001,
        price=150000
    )

    print("Limit order placed successfully!")
    print(response)

except Exception as e:
    print("Error:")
    print(e)