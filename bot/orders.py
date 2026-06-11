from bot.client import client
from bot.logging_config import logging


def place_market_order(symbol, side, quantity):
    response = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="MARKET",
        quantity=quantity
    )

    logging.info(f"MARKET ORDER: {response}")
    return response


def place_limit_order(symbol, side, quantity, price):
    response = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="LIMIT",
        quantity=quantity,
        price=price,
        timeInForce="GTC"
    )

    logging.info(f"LIMIT ORDER: {response}")
    return response