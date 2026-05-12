from ib_insync import *
from zoneinfo import ZoneInfo
import psycopg2

# -----------------------------
# CONNECT TO QUESTDB
# -----------------------------

conn = psycopg2.connect(
    host="127.0.0.1",
    port=8812,
    user="admin",
    password="quest",
    database="qdb"
)

cursor = conn.cursor()

# -----------------------------
# CONNECT TO INTERACTIVE BROKERS
# -----------------------------

ib = IB()
ib.connect('127.0.0.1', 7496, clientId=1)

contracts = [
    Future(symbol='ZC', lastTradeDateOrContractMonth='202607', exchange='CBOT', currency='USD'),
    Future(symbol='ZW', lastTradeDateOrContractMonth='202607', exchange='CBOT', currency='USD'),
    Future(symbol='ZS', lastTradeDateOrContractMonth='202607', exchange='CBOT', currency='USD')
]

ib.qualifyContracts(*contracts)

tick_counter = 0

def onTick(t):

    global tick_counter

    ticker_time = t.time.replace(tzinfo=None)

    for tick in t.tickByTicks:

        tick_time = tick.time.astimezone(ZoneInfo("Asia/Kolkata")).replace(tzinfo=None)

        cursor.execute(
            """
            INSERT INTO future_BidAsk VALUES
            (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """,
            (
                tick_time,
                t.contract.symbol,
                t.contract.localSymbol,
                ticker_time,
                t.bid,
                t.ask,
                t.bidSize,
                t.askSize,
                tick.bidPrice,
                tick.askPrice,
                tick.bidSize,
                tick.askSize,
                tick.tickAttribBidAsk.bidPastLow,
                tick.tickAttribBidAsk.askPastHigh
            )
        )

        tick_counter += 1

        print(
            t.contract.symbol,
            "Bid:", tick.bidPrice,
            "Ask:", tick.askPrice
        )

    conn.commit()


# -----------------------------
# SUBSCRIBE TO BID/ASK STREAMS
# -----------------------------

for contract in contracts:

    ticker = ib.reqTickByTickData(contract, 'BidAsk')
    ticker.updateEvent += onTick


print("Listening for Bid/Ask ticks...")

ib.run()