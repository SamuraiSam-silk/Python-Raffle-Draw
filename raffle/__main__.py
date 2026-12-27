"""Command line entry point: python -m raffle entrants.csv --prize Laptop"""

import argparse
import sys
from collections.abc import Sequence

from raffle.draw import draw_winners, load_entrants


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="raffle", description="Draw raffle winners.")
    parser.add_argument("entrants", help="CSV file with name and tickets columns")
    parser.add_argument("--prize", action="append", required=True, help="repeat for each prize")
    args = parser.parse_args(argv)

    try:
        winners = draw_winners(load_entrants(args.entrants), args.prize)
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    for winner in winners:
        print(f"{winner.prize}: {winner.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
