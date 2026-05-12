# 02 - Commodity Flow

## Modules

- src/commodity/futures_all.py
- src/commodity/quotes.py
- src/utils/commodity_contracts.py

## Data Source

- src/data/commodity_assets.txt

## Futures All Flow

1. Parse command arguments (mode, expiry month, batching).
2. Resolve table name from src/common/tables.py:
   - live -> commodity_futures_all_phase01
   - delayed -> commodity_futures_all_delayed_phase01
3. Build futures contracts from commodity asset file and symbol map.
4. Connect to IBKR and QuestDB.
5. Qualify contracts with paced requests.
6. Subscribe market data.
7. Convert ticks into row tuple.
8. Batch insert rows into QuestDB.

## Quotes Flow (Spot/Future/Option)

1. Parse command arguments.
2. Resolve table name:
   - live -> commodity_quotes_live_phase01
   - delayed -> commodity_quotes_delayed_phase01
3. Load hardcoded sample commodity contracts (spot, future, option).
4. Connect, qualify, subscribe, and write batched rows.

## Output Columns

### futures_all

- quote_time
- mode
- asset_class
- symbol
- exchange
- bid
- ask
- last
- bid_size
- ask_size
- last_size

### quotes

- quote_time
- mode
- asset_class
- contract_type
- symbol
- local_symbol
- bid
- ask
- last
- bid_size
- ask_size
- last_size
