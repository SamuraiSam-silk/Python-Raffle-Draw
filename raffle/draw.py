"""Core raffle logic: load entrants and draw winners."""

import csv
import random
import secrets
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Entrant:
    name: str
    tickets: int


@dataclass
class Winner:
    prize: str
    name: str


def load_entrants(path: str | Path) -> list[Entrant]:
    """Read entrants from a CSV file with the columns name and tickets."""
    with Path(path).open(newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        if not {"name", "tickets"} <= set(reader.fieldnames or []):
            raise ValueError("The CSV file needs the columns name and tickets")
        return [Entrant(row["name"].strip(), int(row["tickets"])) for row in reader]


def draw_winners(
    entrants: Sequence[Entrant],
    prizes: Sequence[str],
    rng: random.Random | None = None,
) -> list[Winner]:
    """Draw one winner per prize. More tickets means a better chance.

    Each entrant can win at most once. Draws use the operating system's secure
    random source unless a test passes in its own generator.
    """
    rng = rng or secrets.SystemRandom()
    if len(prizes) > len(entrants):
        raise ValueError("There are more prizes than entrants")
    if len({entrant.name for entrant in entrants}) < len(entrants):
        raise ValueError("Each entrant must be listed only once")
    for entrant in entrants:
        if entrant.tickets < 1:
            raise ValueError(f"{entrant.name} needs at least one ticket")

    pool = list(entrants)
    winners = []
    for prize in prizes:
        weights = [entrant.tickets for entrant in pool]
        chosen = rng.choices(pool, weights=weights)[0]
        pool.remove(chosen)
        winners.append(Winner(prize, chosen.name))
    return winners
