from bot.orders import place_market_order

try:
    response = place_market_order(
        symbol="BTCUSDT",
        side="BUY",
        quantity=0.001
    )

    print("Order placed successfully!")
    print(response)

except Exception as e:
    print("Error:")
    print(e)