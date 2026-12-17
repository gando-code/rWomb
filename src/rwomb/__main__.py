"""Run all synthetic capability checks."""

import argparse
import json
from datetime import UTC, datetime

from rwomb.engine import SCENARIOS, stress_test


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--trials", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    report = {
        "generated_utc": datetime.now(UTC).isoformat(),
        "scope": "Toy proxy stress tests; neither clinical nor physical validation.",
        "results": [stress_test(key, args.trials, args.seed) for key in SCENARIOS],
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
