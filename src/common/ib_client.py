from __future__ import annotations

from ib_insync import IB

from src.common.settings import IB_HOST, IB_PORT


MARKET_DATA_TYPES = {
    'live': 1,
    'delayed': 3,
}


def connect_ib(client_id: int) -> IB:
    ib = IB()
    ib.connect(IB_HOST, IB_PORT, clientId=client_id)
    return ib