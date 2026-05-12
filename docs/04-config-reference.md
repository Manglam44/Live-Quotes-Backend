# 04 - Config Reference

## Core Config File

- src/common/settings.py

## Important Values

### IBKR Connection

- IB_HOST (default 127.0.0.1)
- IB_PORT (default 7496)

### QuestDB Connection

- QDB_HOST (default 127.0.0.1)
- QDB_PORT (default 8812)
- QDB_USER (default admin)
- QDB_PASSWORD (default quest)
- QDB_DATABASE (default qdb)

### Asset File Paths

- COMMODITY_ASSET_FILE_PATH (optional override)
- CURRENCY_ASSET_FILE_PATH (optional override)

Defaults are:
- src/data/commodity_assets.txt
- src/data/currency_assets.txt

### Runtime Defaults

- COMMODITY_EXPIRY_MONTH
- CURRENCY_FUTURE_EXPIRY
- CURRENCY_OPTION_STRIKE
- REQUEST_DELAY_SECONDS
- FLUSH_INTERVAL_SECONDS
- BATCH_SIZE

### Client IDs

Client IDs are defined per flow and mode in CLIENT_IDS dictionary.

## Table Mapping

- src/common/tables.py keeps all existing table names.
- No new tables are created by the current code.
