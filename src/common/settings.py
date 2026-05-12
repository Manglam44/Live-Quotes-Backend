from __future__ import annotations

import os
from zoneinfo import ZoneInfo

IB_HOST = os.getenv('IB_HOST', '127.0.0.1')
IB_PORT = int(os.getenv('IB_PORT', '7496'))

QDB_HOST = os.getenv('QDB_HOST', '127.0.0.1')
QDB_PORT = int(os.getenv('QDB_PORT', '8812'))
QDB_USER = os.getenv('QDB_USER', 'admin')
QDB_PASSWORD = os.getenv('QDB_PASSWORD', 'quest')
QDB_DATABASE = os.getenv('QDB_DATABASE', 'qdb')

LOCAL_TZ = ZoneInfo(os.getenv('LOCAL_TIMEZONE', 'Asia/Kolkata'))

DEFAULT_COMMODITY_EXPIRY_MONTH = os.getenv('COMMODITY_EXPIRY_MONTH', '202607')
DEFAULT_REQUEST_DELAY_SECONDS = float(os.getenv('REQUEST_DELAY_SECONDS', '0.2'))
DEFAULT_FLUSH_INTERVAL_SECONDS = float(os.getenv('FLUSH_INTERVAL_SECONDS', '2'))
DEFAULT_BATCH_SIZE = int(os.getenv('BATCH_SIZE', '100'))

CLIENT_IDS = {
    ('commodity', 'spot_all', 'live'): int(os.getenv('CLIENT_ID_COMMODITY_SPOT_ALL_LIVE', '44')),
    ('commodity', 'spot_all', 'delayed'): int(os.getenv('CLIENT_ID_COMMODITY_SPOT_ALL_DELAYED', '45')),
    ('commodity', 'futures_all', 'live'): int(os.getenv('CLIENT_ID_COMMODITY_FUTURES_ALL_LIVE', '41')),
    ('commodity', 'futures_all', 'delayed'): int(os.getenv('CLIENT_ID_COMMODITY_FUTURES_ALL_DELAYED', '43')),
    ('commodity', 'options_all', 'live'): int(os.getenv('CLIENT_ID_COMMODITY_OPTIONS_ALL_LIVE', '46')),
    ('commodity', 'options_all', 'delayed'): int(os.getenv('CLIENT_ID_COMMODITY_OPTIONS_ALL_DELAYED', '47')),
    ('currency', 'spot_all', 'live'): int(os.getenv('CLIENT_ID_CURRENCY_SPOT_ALL_LIVE', '40')),
    ('currency', 'spot_all', 'delayed'): int(os.getenv('CLIENT_ID_CURRENCY_SPOT_ALL_DELAYED', '42')),
    ('currency', 'futures_all', 'live'): int(os.getenv('CLIENT_ID_CURRENCY_FUTURES_ALL_LIVE', '48')),
    ('currency', 'futures_all', 'delayed'): int(os.getenv('CLIENT_ID_CURRENCY_FUTURES_ALL_DELAYED', '49')),
    ('currency', 'options_all', 'live'): int(os.getenv('CLIENT_ID_CURRENCY_OPTIONS_ALL_LIVE', '50')),
    ('currency', 'options_all', 'delayed'): int(os.getenv('CLIENT_ID_CURRENCY_OPTIONS_ALL_DELAYED', '51')),
}