# IBKR Phase 01 Documentation

This folder explains the current src-based implementation step by step.

## Read In This Order

1. [01-structure.md](01-structure.md)
2. [02-commodity-flow.md](02-commodity-flow.md)
3. [03-currency-flow.md](03-currency-flow.md)
4. [04-config-reference.md](04-config-reference.md)
5. [05-runbook.md](05-runbook.md)

## Purpose

- Keep commodity and currency logic separated.
- Keep shared logic in common modules.
- Use existing QuestDB tables (no new table creation).
- Use one launcher command pattern through src.runner.
