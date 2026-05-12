from __future__ import annotations

import argparse
from datetime import datetime

from src.common.ib_client import MARKET_DATA_TYPES, connect_ib
from src.common.questdb import QuestDBBatchWriter, connect_questdb
from src.common.settings import CLIENT_IDS, DEFAULT_BATCH_SIZE, DEFAULT_COMMODITY_EXPIRY_MONTH, DEFAULT_FLUSH_INTERVAL_SECONDS, DEFAULT_REQUEST_DELAY_SECONDS, LOCAL_TZ
from src.common.streaming import qualify_contracts, run_forever, subscribe_market_data
from src.common.tables import get_table_name
from src.utils.commodity_contracts import load_commodity_options
from src.utils.validators import valid_price, valid_size


COLUMNS = (
    'quote_time',
    'ticker_time',
    'ticker_time_zone',
    'mode',
    'asset_class',
    'instrument_type',
    'name',
    'symbol',
    'pair',
    'exchange',
    'expiry',
    'strike',
    'right',
    'underlying',
    'bid',
    'ask',
    'last',
    'bid_size',
    'ask_size',
    'last_size',
)


def build_handler(writer, mode: str, spec):
    def on_update(ticker):
        if not (valid_price(ticker.bid) or valid_price(ticker.ask) or valid_price(ticker.last)):
            return

        tick_time = ticker.time
        now = datetime.now(LOCAL_TZ).replace(tzinfo=None)
        ib_ticker_time = tick_time.replace(tzinfo=None) if tick_time else None
        ib_ticker_time_zone = str(tick_time.tzinfo) if tick_time and tick_time.tzinfo else None
        strike = getattr(ticker.contract, 'strike', None)
        writer.add(
            (
                now,
                ib_ticker_time,
                ib_ticker_time_zone,
                mode.upper(),
                'commodity',
                spec.metadata.get('instrument_type', 'option'),
                spec.metadata['display_name'],
                ticker.contract.symbol,
                None,
                ticker.contract.exchange,
                getattr(ticker.contract, 'lastTradeDateOrContractMonth', spec.metadata.get('expiry')),
                float(strike) if strike is not None else None,
                getattr(ticker.contract, 'right', spec.metadata.get('right')),
                spec.metadata.get('underlying', ticker.contract.symbol),
                ticker.bid if valid_price(ticker.bid) else None,
                ticker.ask if valid_price(ticker.ask) else None,
                ticker.last if valid_price(ticker.last) else None,
                ticker.bidSize if valid_size(ticker.bidSize) else None,
                ticker.askSize if valid_size(ticker.askSize) else None,
                ticker.lastSize if valid_size(ticker.lastSize) else None,
            )
        )
        # print(f"{now} | {mode.upper()} | commodity option | {ticker.contract.symbol}")

    return on_update


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description='Commodity options all streamer')
    parser.add_argument('--mode', choices=('live', 'delayed'), default='delayed')
    parser.add_argument('--expiry-month', default=DEFAULT_COMMODITY_EXPIRY_MONTH)
    parser.add_argument('--batch-size', type=int, default=DEFAULT_BATCH_SIZE)
    parser.add_argument('--flush-interval-seconds', type=float, default=DEFAULT_FLUSH_INTERVAL_SECONDS)
    parser.add_argument('--request-delay-seconds', type=float, default=DEFAULT_REQUEST_DELAY_SECONDS)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    table_name = get_table_name('commodity')
    client_id = CLIENT_IDS[('commodity', 'options_all', args.mode)]
    specs = load_commodity_options(args.expiry_month)

    ib = connect_ib(client_id)
    conn = connect_questdb()
    writer = QuestDBBatchWriter(conn, table_name, COLUMNS, args.batch_size, args.flush_interval_seconds)

    try:
        qualified = qualify_contracts(ib, specs, args.request_delay_seconds)
        subscribe_market_data(
            ib,
            qualified,
            MARKET_DATA_TYPES[args.mode],
            args.request_delay_seconds,
            lambda spec: build_handler(writer, args.mode, spec),
        )
        print(f'Listening for commodity options all {args.mode}')
        run_forever(ib, writer)
    finally:
        writer.close()
        conn.close()
        ib.disconnect()


if __name__ == '__main__':
    main()
