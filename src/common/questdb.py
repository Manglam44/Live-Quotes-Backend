from __future__ import annotations

import time
from typing import Sequence, Tuple

import psycopg2
from psycopg2.extras import execute_values

from src.common.settings import QDB_DATABASE, QDB_HOST, QDB_PASSWORD, QDB_PORT, QDB_USER

_COLUMN_TYPES: dict[str, str] = {
    'quote_time':     'TIMESTAMP',
    'ticker_time':    'TIMESTAMP',
    'ticker_time_zone': 'SYMBOL',
    'mode':           'SYMBOL',
    'asset_class':    'SYMBOL',
    'instrument_type': 'SYMBOL',
    'name':           'SYMBOL',
    'symbol':         'SYMBOL',
    'pair':           'SYMBOL',
    'exchange':       'SYMBOL',
    'expiry':         'SYMBOL',
    'strike':         'DOUBLE',
    'right':          'SYMBOL',
    'underlying':     'SYMBOL',
    'contract_type':  'SYMBOL',
    'local_symbol':   'SYMBOL',
    'bid':            'DOUBLE',
    'ask':            'DOUBLE',
    'last':           'DOUBLE',
    'bid_size':       'DOUBLE',
    'ask_size':       'DOUBLE',
    'last_size':      'DOUBLE',
}


def connect_questdb():
    return psycopg2.connect(
        host=QDB_HOST,
        port=QDB_PORT,
        user=QDB_USER,
        password=QDB_PASSWORD,
        database=QDB_DATABASE,
    )


def ensure_table(conn, table_name: str, columns: Sequence[str]) -> None:
    col_defs = ', '.join(
        f'{col} {_COLUMN_TYPES[col]}' for col in columns
    )
    ddl = (
        f'CREATE TABLE IF NOT EXISTS {table_name} '
        f'({col_defs}) '
        f'TIMESTAMP(quote_time) PARTITION BY DAY WAL'
    )
    try:
        cur = conn.cursor()
        cur.execute(ddl)
        conn.commit()
        cur.close()
    except Exception as exc:
        conn.rollback()
        raise RuntimeError(
            f'Could not auto-create table "{table_name}".\n'
            f'Run this SQL in QuestDB console (http://localhost:9000):\n\n'
            f'  {ddl};\n'
        ) from exc

    # Ensure newly added columns exist on already-created tables.
    # Existing rows will remain NULL for the new columns.
    for col in columns:
        alter_sql = f'ALTER TABLE {table_name} ADD COLUMN {col} {_COLUMN_TYPES[col]}'
        try:
            cur = conn.cursor()
            cur.execute(alter_sql)
            conn.commit()
            cur.close()
        except Exception as exc:
            conn.rollback()
            if 'already exists' in str(exc).lower():
                continue
            raise RuntimeError(
                f'Could not ensure column "{col}" on table "{table_name}".\n'
                f'Run this SQL in QuestDB console (http://localhost:9000):\n\n'
                f'  {alter_sql};\n'
            ) from exc


class QuestDBBatchWriter:
    def __init__(self, conn, table_name: str, columns: Sequence[str], batch_size: int, flush_interval_seconds: float):
        self.conn = conn
        self.table_name = table_name
        self.columns = tuple(columns)
        self.batch_size = batch_size
        self.flush_interval_seconds = flush_interval_seconds
        self.buffer: list[Tuple[object, ...]] = []
        self.last_flush_time = time.monotonic()
        ensure_table(conn, table_name, columns)
        self.cursor = conn.cursor()

    def add(self, row: Tuple[object, ...]) -> None:
        self.buffer.append(row)
        if len(self.buffer) >= self.batch_size:
            self.flush()

    def flush_if_due(self) -> None:
        if self.buffer and (time.monotonic() - self.last_flush_time) >= self.flush_interval_seconds:
            self.flush()

    def flush(self) -> None:
        if not self.buffer:
            return

        columns_sql = ', '.join(self.columns)
        execute_values(
            self.cursor,
            f'INSERT INTO {self.table_name} ({columns_sql}) VALUES %s',
            self.buffer,
        )
        self.conn.commit()
        print(f'Inserted {len(self.buffer)} rows into {self.table_name}')
        self.buffer.clear()
        self.last_flush_time = time.monotonic()

    def close(self) -> None:
        try:
            self.flush()
        finally:
            self.cursor.close()