"""Zero-dependency E-commerce / Xianyu / PDD / Taobao real profit & break-even ROI calculator."""

from __future__ import annotations

import argparse
import json


def calc_profit(price: float, cost: float, shipping: float, fee_rate: float, return_rate: float) -> dict[str, float]:
    effective_rev = price * (1.0 - return_rate)
    fee = effective_rev * fee_rate
    net = effective_rev - cost - shipping - fee
    margin = (net / price * 100.0) if price > 0 else 0.0
    breakeven_roi = (price / net) if net > 0 else 0.0
    return {
        "price": round(price, 2),
        "net_profit": round(net, 2),
        "margin_pct": round(margin, 2),
        "breakeven_roi": round(breakeven_roi, 2),
    }


def self_test() -> int:
    res = calc_profit(price=100.0, cost=40.0, shipping=5.0, fee_rate=0.05, return_rate=0.10)
    assert res["net_profit"] == 40.5, res
    assert res["breakeven_roi"] == 2.47, res
    print("ecommerce-profit-calc --self-test PASSED")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description="E-commerce Profit & Break-even ROI Calculator")
    p.add_argument("--price", type=float, default=29.9)
    p.add_argument("--cost", type=float, default=10.0)
    p.add_argument("--shipping", type=float, default=3.0)
    p.add_argument("--fee-rate", type=float, default=0.05)
    p.add_argument("--return-rate", type=float, default=0.05)
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    if args.self_test:
        return self_test()
    print(json.dumps(calc_profit(args.price, args.cost, args.shipping, args.fee_rate, args.return_rate), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
