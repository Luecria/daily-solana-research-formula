from pathlib import Path


FORMULA = "06:00 UTC daily. 1) CoinGecko: SOL/USD, 24h %. 2) Helius RPC: TPS, slot lag, failed-tx %. 3) Birdeye: top-10 DEX pair volume, new pools. 4) Santiment + X: SOL social volume vs 7d median. 5) Dune: active wallets, staked SOL. ACT if |24h|>8%, TPS<2000, failed-tx>15%, social>3x median, or wallets -20% WoW; else log only. Alerts: Telegram @SolDailyBot, digest 06:15 UTC, ACT max 3/day, dedup (signal,day) in SQLite, 6h cooldown. GPT-5.2 scores ACT 0-100; <60 to digest. Feed down: retry 3x backoff, page, skip step, never halt. Sunday: same loop, thresholds x1.5. Cost <$2/day."


def main() -> None:
    assert 1 <= len(FORMULA) <= 600 and FORMULA.strip()
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes(FORMULA.encode("utf-8"))
    print(FORMULA)


if __name__ == "__main__":
    main()
