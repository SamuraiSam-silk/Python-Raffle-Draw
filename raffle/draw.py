"""Core raffle logic: load entrants and draw winners."""

import csv
import random
from dataclasses import dataclass


@dataclass
class Entrant:
    name: str
    tickets: int


@dataclass
class Winner:
    prize: str
    name: str


def load_entrants(path):
    """Read entrants from a CSV file with the columns name and tickets."""
    entrants = []
    with open(path, newline="") as file:
        for row in csv.DictReader(file):
            entrants.append(Entrant(row["name"].strip(), int(row["tickets"])))
    return entrants


def draw_winners(entrants, prizes, rng=None):
    """Draw one winner per prize. More tickets means a better chance.

    Each entrant can win at most once.
    """
    rng = rng or random.Random()
    if len(prizes) > len(entrants):
        raise ValueError("There are more prizes than entrants")

    pool = list(entrants)
    winners = []
    for prize in prizes:
        weights = [entrant.tickets for entrant in pool]
        chosen = rng.choices(pool, weights=weights)[0]
        pool.remove(chosen)
        winners.append(Winner(prize, chosen.name))
    return winners
