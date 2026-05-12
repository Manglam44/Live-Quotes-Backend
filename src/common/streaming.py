from __future__ import annotations

from typing import Callable, Iterable, List

from ib_insync import Future

from src.common.models import ContractSpec


def resolve_future_fallback(ib, contract: Future):
    lookup = Future(
        symbol=contract.symbol,
        exchange=contract.exchange,
        currency=contract.currency,
        multiplier=contract.multiplier,
        tradingClass=contract.tradingClass,
    )
    details = ib.reqContractDetails(lookup)
    if not details:
        return None

    # Pick the nearest available expiry returned by IB for this symbol/exchange.
    contracts = [d.contract for d in details if getattr(d.contract, 'lastTradeDateOrContractMonth', None)]
    if not contracts:
        return details[0].contract

    return sorted(contracts, key=lambda c: c.lastTradeDateOrContractMonth)[0]


def qualify_contracts(ib, specs: Iterable[ContractSpec], request_delay_seconds: float) -> List[ContractSpec]:
    qualified: List[ContractSpec] = []
    for spec in specs:
        fallback_error = None

        def try_future_fallback() -> bool:
            nonlocal fallback_error
            if not isinstance(spec.contract, Future):
                return False
            try:
                fallback = resolve_future_fallback(ib, spec.contract)
                if fallback is None:
                    return False

                result = ib.qualifyContracts(fallback)
                if not result:
                    return False

                spec.contract = result[0]
                qualified.append(spec)
                print(
                    f"Qualified {spec.metadata.get('display_name', spec.metadata.get('display_code', spec.contract_type))} "
                    f"with fallback expiry {spec.contract.lastTradeDateOrContractMonth}"
                )
                return True
            except Exception as exc:
                fallback_error = exc
                return False

        try:
            result = ib.qualifyContracts(spec.contract)
            if result:
                spec.contract = result[0]
                qualified.append(spec)
                print(f"Qualified {spec.metadata.get('display_name', spec.metadata.get('display_code', spec.contract_type))}")
            elif not try_future_fallback():
                if fallback_error is not None:
                    print(
                        f"SKIPPED {spec.metadata.get('display_code', spec.contract_type)} -> "
                        f"no contract match and fallback failed: {fallback_error}"
                    )
                else:
                    print(f"SKIPPED {spec.metadata.get('display_code', spec.contract_type)} -> no contract match")
        except Exception as exc:
            if not try_future_fallback():
                print(f"SKIPPED {spec.metadata.get('display_code', spec.contract_type)} -> {exc}")

        ib.sleep(request_delay_seconds)

    return qualified


def subscribe_market_data(ib, specs: Iterable[ContractSpec], market_data_type: int, request_delay_seconds: float, handler_factory: Callable[[ContractSpec], Callable]) -> None:
    ib.reqMarketDataType(market_data_type)
    for spec in specs:
        ticker = ib.reqMktData(spec.contract, '', False, False)
        ticker.updateEvent += handler_factory(spec)
        print(f"Subscribed {spec.metadata.get('display_name', spec.contract_type)}")
        ib.sleep(request_delay_seconds)


def run_forever(ib, writer) -> None:
    while True:
        ib.sleep(0.5)
        writer.flush_if_due()