# 03 - Currency Flow

## Modules

- src/currency/quotes_all.py
- src/currency/quotes.py
- src/utils/currency_contracts.py

## Data Source

- src/data/currency_assets.txt

## Quotes All Flow

1. Parse command arguments (mode and batching).
2. Resolve table name:
   - live -> currency_quotes_all_phase01
   - delayed -> currency_quotes_all_delayed_phase01
3. Load currency pairs from currency asset file.
4. Convert pair code like EUR USD to EURUSD.
5. Connect to IBKR and QuestDB.
6. Qualify contracts and subscribe with pacing.
7. Batch insert rows into QuestDB.

## Quotes Flow (Spot/Future/Option)

1. Parse command arguments.
2. Resolve table name:
   - live -> currency_quotes_live_phase01
   - delayed -> currency_quotes_delayed_phase01
3. Load sample contracts (spot, future, option).
4. Connect, qualify, subscribe, and write batched rows.

## Output Columns

### quotes_all

- quote_time
- mode
- asset_class
- pair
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
