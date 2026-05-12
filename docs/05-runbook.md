# 05 - Runbook

## Where To Run Commands

Run from project root folder.

## Single Launcher Syntax

```bash
python -m src.runner --asset <commodity|currency> --flow <flow_name> --mode <live|delayed>
```

## Commodity First (Recommended Order)

1. python -m src.runner --asset commodity --flow futures_all --mode delayed
2. python -m src.runner --asset commodity --flow futures_all --mode live
3. python -m src.runner --asset commodity --flow quotes --mode delayed
4. python -m src.runner --asset commodity --flow quotes --mode live

## Currency Next

1. python -m src.runner --asset currency --flow quotes_all --mode delayed
2. python -m src.runner --asset currency --flow quotes_all --mode live
3. python -m src.runner --asset currency --flow quotes --mode delayed
4. python -m src.runner --asset currency --flow quotes --mode live

## Useful Optional Flags

- --batch-size 200
- --flush-interval-seconds 2
- --request-delay-seconds 0.2
- --expiry-month 202607 (commodity flows)

## Troubleshooting

### Module error from src folder

If you are inside src folder, use:

```bash
python -m runner --asset commodity --flow futures_all --mode delayed
```

### Invalid/Unknown contract (IBKR error 200)

This means symbol/exchange/expiry mapping is not valid for your account or market.
Check mappings in:

- src/utils/commodity_contracts.py
- src/utils/currency_contracts.py

### Bytecode files (.pyc)

.pyc files are cache files in __pycache__. They are safe to ignore.
