from ib_insync import *
from zoneinfo import ZoneInfo
from openpyxl import Workbook

ib = IB()
ib.connect('127.0.0.1', 7496, clientId=1)

contract = Forex('AUDUSD')
ib.qualifyContracts(contract)

ticker = ib.reqTickByTickData(contract, 'Last')

wb = Workbook()
ws = wb.active
ws.title = "USDJPY_TICKS"

# Excel header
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

    # if tick_counter % 100 == 0:
        wb.save("USDJPY_Last.xlsx")
        print("Saved 100 ticks")

ticker.updateEvent += onTick

ib.run()