from .client import BinanceFuturesRESTClient
from .validators import *

def place_order(symbol, side, order_type, quantity, price=None):
    validate_side(side)
    validate_type(order_type)
    validate_quantity(quantity)
    validate_price(order_type, price)

    client = BinanceFuturesRESTClient()

    order = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity
    }

    if order_type == "LIMIT":
        order["price"] = price
        order["timeInForce"] = "GTC"

    return client.place_order(order)

