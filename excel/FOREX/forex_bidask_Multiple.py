from ib_insync import *
from zoneinfo import ZoneInfo

ib = IB()
ib.connect('127.0.0.1', 7496, clientId=1)

pairs = (
    'EURUSD','USDJPY','GBPUSD','AUDUSD','USDCAD')

contracts = [Forex(pair) for pair in pairs]

# qualify all contracts
ib.qualifyContracts(*contracts)

def onTick(t):
    time_ind = t.time.astimezone(ZoneInfo('Asia/Kolkata'))
    print(t.contract.localSymbol, "|", time_ind, "|", t)
    print("----------------------------------")

tickers = []

for contract in contracts:
    ticker = ib.reqTickByTickData(contract, 'BidAsk')
    ticker.updateEvent += onTick
    tickers.append(ticker)


ib.run()
