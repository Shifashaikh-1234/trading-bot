import os
from datetime import datetime
from dotenv import load_dotenv, find_dotenv
from .logging_config import setup_logger

# ✅ CRITICAL: load .env here
load_dotenv(find_dotenv())

logger = setup_logger()

DRY_RUN = os.getenv("DRY_RUN", "false").lower() == "true"

def place_order(symbol, side, order_type, quantity, price=None):
    """
    Places a MARKET or LIMIT order.
    In DRY_RUN mode, simulates Binance Futures Testnet response.
    """

    if DRY_RUN:
        logger.info("DRY_RUN enabled — simulating order execution")

        mock_response = {
            "orderId": int(datetime.now().timestamp()),
            "symbol": symbol,
            "status": "FILLED" if order_type == "MARKET" else "NEW",
            "cumQty": str(quantity),
            "avgPrice": str(price if price else "50000"),
            "type": order_type,
            "side": side,
            "timestamp": datetime.utcnow().isoformat()
        }

        logger.info(f"Mock order response: {mock_response}")
        return mock_response

    # --- REAL MODE (will NOT run when DRY_RUN=true) ---
    from .client import get_client
    client = get_client()

    logger.info(
        f"Placing REAL order | {symbol} {side} {order_type} qty={quantity} price={price}"
    )

    if order_type == "MARKET":
        return client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

    if order_type == "LIMIT":
        return client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )
