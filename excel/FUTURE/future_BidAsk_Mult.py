from ib_insync import *
from zoneinfo import ZoneInfo
from openpyxl import Workbook

ib = IB()
ib.connect('127.0.0.1', 7496, clientId=1)

# Define multiple futures
contracts = [
    Future(symbol='ZC', lastTradeDateOrContractMonth='202607', exchange='CBOT', currency='USD'),  # Corn
    Future(symbol='ZW', lastTradeDateOrContractMonth='202607', exchange='CBOT', currency='USD'),  # Wheat
    Future(symbol='ZS', lastTradeDateOrContractMonth='202607', exchange='CBOT', currency='USD'),  # Soybean
]

ib.qualifyContracts(*contracts)

wb = Workbook()
ws = wb.active
ws.title = "FUTURE_BIDASK"

ws.append([
    "symbol",
    "localSymbol",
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
            t.contract.symbol,
            t.contract.localSymbol,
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

        print(t.contract.symbol, tick.bidPrice)

    if tick_counter % 50 == 0:
        wb.save("Multi_Futures_BidAsk.xlsx")
        print("Saved 50 ticks")


# Subscribe to tick streams
for contract in contracts:
    ticker = ib.reqTickByTickData(contract, 'BidAsk')
    ticker.updateEvent += onTick


ib.run()