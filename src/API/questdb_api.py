from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from psycopg2.extras import RealDictCursor

from src.common.questdb import connect_questdb
from src.common.tables import TABLES

class SymbolRequest(BaseModel):
    symbol: str

router = APIRouter(prefix="/questdb", tags=["questdb"])


@router.get("/{asset_group}")
def get_questdb_table(
    asset_group: str,
    limit: int = Query(1000, ge=1, le=1000, description="Maximum number of rows to return."),
    start_time: str | None = Query(None, description="ISO timestamp to filter quote_time >= start_time."),
    end_time: str | None = Query(None, description="ISO timestamp to filter quote_time <= end_time."),
) -> list[dict[str, Any]]:
    """Fetch rows from a QuestDB table for the given asset group."""
    table_name = TABLES.get(asset_group) or 'commodity_all_phase_new'
    if table_name is None:
        raise HTTPException(status_code=404, detail=f"Unknown asset_group '{asset_group}'. Available: {list(TABLES.keys())}")

    sql = f"SELECT * FROM {table_name}"
    params: list[Any] = []
    filters: list[str] = []

    if start_time is not None:
        filters.append("quote_time >= %s")
        params.append(start_time)
    if end_time is not None:
        filters.append("quote_time <= %s")
        params.append(end_time)
    if filters:
        sql += " WHERE " + " AND ".join(filters)

    sql += " ORDER BY quote_time DESC LIMIT %s"
    params.append(limit)

    conn = connect_questdb()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(sql, tuple(params))
            rows = cursor.fetchall()
    finally:
        conn.close()

    return [dict(row) for row in rows]


@router.post("/commodity")
def get_commodity_by_symbol(
    request: SymbolRequest,
    limit: int = Query(1000, ge=1, le=1000, description="Maximum number of rows to return."),
    start_time: str | None = Query(None, description="ISO timestamp to filter quote_time >= start_time."),
    end_time: str | None = Query(None, description="ISO timestamp to filter quote_time <= end_time."),
) -> list[dict[str, Any]]:
    """Fetch rows from commodity_all_phase01 table for the given symbol."""
    symbol = request.symbol
    table_name = 'commodity_all_phase_new'

    sql = f"SELECT * FROM {table_name} WHERE symbol = %s"
    params: list[Any] = [symbol]
    filters: list[str] = []

    if start_time is not None:
        filters.append("quote_time >= %s")
        params.append(start_time)
    if end_time is not None:
        filters.append("quote_time <= %s")
        params.append(end_time)
    if filters:
        sql += " AND " + " AND ".join(filters)

    sql += " ORDER BY quote_time DESC LIMIT %s"
    params.append(limit)

    conn = connect_questdb()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(sql, tuple(params))
            rows = cursor.fetchall()
    finally:
        conn.close()

    return [dict(row) for row in rows]
