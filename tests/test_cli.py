import pytest

from raffle.__main__ import main


@pytest.fixture
def csv_path(tmp_path):
    path = tmp_path / "entrants.csv"
    path.write_text("name,tickets\nAda,5\nBola,1\n")
    return str(path)


def test_prints_a_line_for_each_prize(csv_path, capsys):
    assert main([csv_path, "--prize", "Laptop", "--prize", "Mug"]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert [line.split(": ")[0] for line in lines] == ["Laptop", "Mug"]
    assert {line.split(": ")[1] for line in lines} == {"Ada", "Bola"}


def test_missing_file_gives_a_clear_error(capsys):
    assert main(["no-such-file.csv", "--prize", "Mug"]) == 1
    assert "Error:" in capsys.readouterr().err


def test_too_many_prizes_gives_a_clear_error(csv_path, capsys):
    assert main([csv_path, "--prize", "A", "--prize", "B", "--prize", "C"]) == 1
    assert "more prizes than entrants" in capsys.readouterr().err
