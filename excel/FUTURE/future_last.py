from ib_insync import *
from zoneinfo import ZoneInfo
from openpyxl import Workbook

ib = IB()
ib.connect('127.0.0.1', 7496, clientId=1)

contract = Future(
    symbol='ZC',
    lastTradeDateOrContractMonth='20260714',
    exchange='CBOT',
    currency='USD'
)

ib.qualifyContracts(contract)

ticker = ib.reqTickByTickData(contract, 'Last')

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

        print("Tick:", t)

    # Save every 50 ticks to avoid file lock
    if tick_counter % 2 == 0:
        wb.save("Corn_Last.xlsx")
        print("Saved", tick_counter, "ticks")


ticker.updateEvent += onTick

ib.run()