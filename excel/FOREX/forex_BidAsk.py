from ib_insync import *
from zoneinfo import ZoneInfo
from openpyxl import Workbook

ib = IB()
ib.connect('127.0.0.1', 7496, clientId=1)

contract = Forex('EURUSD')

ib.qualifyContracts(contract)

ticker = ib.reqTickByTickData(contract, 'BidAsk')

wb = Workbook()
ws = wb.active
ws.title = "EURUSD_TICKS"

ws.append([
    "ticker_time",
    "bid",
    "ask",
    "bidSize",
    "askSize",
    "tick_time",
    "bidPrice",
    "askPrice",
    "tick_bidSize",
    "tick_askSize",
    "bidPastLow",
    "askPastHigh"
])

tick_counter = 0

def onTick(t):

    global tick_counter

    ticker_time = t.time.astimezone(ZoneInfo('Asia/Kolkata'))

    for tick in t.tickByTicks:

        tick_time = tick.time.astimezone(ZoneInfo('Asia/Kolkata'))

        ws.append([
            str(ticker_time),
            t.bid,
            t.ask,
            t.bidSize,
            t.askSize,
            str(tick_time),
            tick.bidPrice,
            tick.askPrice,
            tick.bidSize,
            tick.askSize,
            tick.tickAttribBidAsk.bidPastLow,
            tick.tickAttribBidAsk.askPastHigh
        ])

        tick_counter += 1

    # Save every 100 ticks
    if tick_counter % 100 == 0:
        wb.save("EURUSD_BidAsk.xlsx")
        print("Saved 100 ticks")

ticker.updateEvent += onTick

ib.run()