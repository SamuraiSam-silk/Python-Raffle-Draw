import random

import pytest

from raffle.draw import Entrant, draw_winners, load_entrants


@pytest.fixture
def entrants():
    return [Entrant("Ada", 5), Entrant("Bola", 1), Entrant("Chidi", 3)]


def test_load_entrants_reads_names_and_tickets(tmp_path):
    path = tmp_path / "entrants.csv"
    path.write_text("name,tickets\nAda,5\n Bola ,1\n")
    assert load_entrants(path) == [Entrant("Ada", 5), Entrant("Bola", 1)]


def test_one_winner_per_prize_in_order(entrants):
    winners = draw_winners(entrants, ["Laptop", "Mug"])
    assert [winner.prize for winner in winners] == ["Laptop", "Mug"]


def test_nobody_wins_twice(entrants):
    for seed in range(200):
        winners = draw_winners(entrants, ["A", "B", "C"], random.Random(seed))
        assert len({winner.name for winner in winners}) == 3


def test_entrant_list_is_not_changed(entrants):
    before = list(entrants)
    draw_winners(entrants, ["A", "B"])
    assert entrants == before


def test_more_tickets_win_more_often(entrants):
    rng = random.Random(1)
    wins = [draw_winners(entrants, ["A"], rng)[0].name for _ in range(9000)]
    assert wins.count("Ada") == pytest.approx(5000, abs=250)
    assert wins.count("Bola") == pytest.approx(1000, abs=250)


def test_more_prizes_than_entrants_is_an_error(entrants):
    with pytest.raises(ValueError, match="more prizes than entrants"):
        draw_winners(entrants, ["A", "B", "C", "D"])


@pytest.mark.parametrize("tickets", [0, -1])
def test_entrants_need_at_least_one_ticket(tickets):
    with pytest.raises(ValueError, match="at least one ticket"):
        draw_winners([Entrant("Ada", 5), Entrant("Bola", tickets)], ["A"])


def test_duplicate_names_are_an_error():
    with pytest.raises(ValueError, match="only once"):
        draw_winners([Entrant("Ada", 5), Entrant("Ada", 1)], ["A"])


def test_missing_columns_are_an_error(tmp_path):
    path = tmp_path / "entrants.csv"
    path.write_text("person,count\nAda,5\n")
    with pytest.raises(ValueError, match="columns name and tickets"):
        load_entrants(path)
