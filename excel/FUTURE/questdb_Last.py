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
    Future(symbol='ZC', lastTradeDateOrContractMonth='202607', exchange='CBOT', currency='USD'),  # Corn
    Future(symbol='ZS', lastTradeDateOrContractMonth='202607', exchange='CBOT', currency='USD'),  # Soybean
    Future(symbol='ZW', lastTradeDateOrContractMonth='202607', exchange='CBOT', currency='USD'),  # Wheat
]

# qualify all contracts
ib.qualifyContracts(*contracts)
tick_counter = 0


def onTick(t):

    global tick_counter

    ticker_time = t.time.replace(tzinfo=None)

    for tick in t.tickByTicks:

        tick_time = tick.time.astimezone(ZoneInfo("Asia/Kolkata")).replace(tzinfo=None)
        cursor.execute(
            """
            INSERT INTO future_last VALUES
            (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """,
            (
                tick_time,
                t.contract.symbol,
                t.contract.localSymbol,
                t.last,
                t.lastSize,
                tick.tickType,
                ticker_time,
                tick.price,
                tick.size,
                tick.tickAttribLast.pastLimit,
                tick.tickAttribLast.unreported,
                tick.exchange,
                tick.specialConditions
            )
        )
        tick_counter += 1
        print(
            t.contract.symbol,
            "Last:", tick.price,
            "Size:", tick.size
        )

    conn.commit()

for contract in contracts:
    
    ticker = ib.reqTickByTickData(contract, 'Last')
    ticker.updateEvent += onTick


ib.run()