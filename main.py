from fastapi import FastAPI, Request
import alpaca_trade_api as tradeapi

app = FastAPI()

API_KEY = "PKVIQ72MKBHCCC4OT5HBLBFGVC"
SECRET_KEY = "d6fKqWioRZG74EMZkjEbmLHMJwCjrzDyPUaExsi4K7h"
BASE_URL = "https://paper-api.alpaca.markets"

api = tradeapi.REST(API_KEY, SECRET_KEY, BASE_URL)

@app.post("/webhook")
async def webhook(request: Request):
    data = await request.json()
    signal = data.get("signal")
    price = float(data.get("price"))

    if signal == "buy":
        api.submit_order(
            symbol="KO",
            qty=10,
            side="buy",
            type="limit",
            limit_price=price,
            time_in_force="ioc"
        )

    if signal == "sell":
        api.submit_order(
            symbol="KO",
            qty=10,
            side="sell",
            type="limit",
            limit_price=price,
            time_in_force="ioc"
        )

    return {"status": "ok"}
