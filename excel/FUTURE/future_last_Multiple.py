from ib_insync import *
from zoneinfo import ZoneInfo
from openpyxl import Workbook

ib = IB()
ib.connect('127.0.0.1', 7496, clientId=1)

# ---------- MULTIPLE FUTURES CONTRACTS ----------
contracts = [
    Future(symbol='ZC', lastTradeDateOrContractMonth='202607', exchange='CBOT', currency='USD'),  # Corn
    Future(symbol='ZS', lastTradeDateOrContractMonth='202607', exchange='CBOT', currency='USD'),  # Soybean
    Future(symbol='ZW', lastTradeDateOrContractMonth='202607', exchange='CBOT', currency='USD'),  # Wheat
]

# qualify all contracts
ib.qualifyContracts(*contracts)

# ---------- EXCEL SETUP ----------
wb = Workbook()
ws = wb.active
ws.title = "FUTURE_TICKS"

ws.append([
    "ticker_time",
    "symbol",
    "localSymbol",
    "last",
    "lastSize",
    "tickType",
    "tick_time",
    "price",
    "size",
    "pastLimit",
    "unreported",
    "exchange",
    "specialConditions"
])

tick_counter = 0


# ---------- TICK HANDLER ----------
def onTick(t):
    global tick_counter

    if not t.tickByTicks:
        return

    ticker_time = t.time.astimezone(ZoneInfo('Asia/Kolkata'))

    for tick in t.tickByTicks:

        tick_time = tick.time.astimezone(ZoneInfo('Asia/Kolkata'))

        ws.append([
            str(ticker_time),
            t.contract.symbol,
            t.contract.localSymbol,
            t.last,
            t.lastSize,
            tick.tickType,
            str(tick_time),
            tick.price,
            tick.size,
            tick.tickAttribLast.pastLimit,
            tick.tickAttribLast.unreported,
            tick.exchange,
            tick.specialConditions
        ])

        tick_counter += 1

        print(t.contract.symbol, "Tick:", tick)

    # Save periodically
    # if tick_counter % 50 == 0:
    #     wb.save("Futures_Last.xlsx")
    #     print("Saved", tick_counter, "ticks")


# ---------- START STREAM FOR EACH MARKET ----------
for contract in contracts:
    ticker = ib.reqTickByTickData(contract, 'Last')
    ticker.updateEvent += onTick


ib.run()