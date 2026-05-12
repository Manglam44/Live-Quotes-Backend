# 01 - Folder Structure

## Current Project Layout (Important Parts)

```text
src/
  runner.py
  common/
    ib_client.py
    models.py
    questdb.py
    quote_utils.py
    settings.py
    streaming.py
    tables.py
  commodity/
    futures_all.py
    quotes.py
  currency/
    quotes_all.py
    quotes.py
  utils/
    assets.py
    commodity_contracts.py
    currency_contracts.py
    validators.py
  data/
    commodity_assets.txt
    currency_assets.txt
```

## What Each Folder Means

- src/common: Shared configuration and reusable runtime pieces.
- src/commodity: Commodity stream entry modules.
- src/currency: Currency stream entry modules.
- src/utils: Contract builders and validators.
- src/data: Input asset files split by asset type.

## Main Entry Point

- Launcher: src/runner.py
- It routes to one of:
  - src.commodity.futures_all
  - src.commodity.quotes
  - src.currency.quotes_all
  - src.currency.quotes
