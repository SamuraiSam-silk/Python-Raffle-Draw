# Raffle Draw

A small command line raffle. It reads entrants from a CSV file and draws one winner per prize.
More tickets means a better chance, and nobody wins twice.

## Run it

```
python -m raffle entrants.csv --prize Laptop --prize Mug
```

The CSV file needs two columns, `name` and `tickets`. Python 3.11 or newer is required.

## Run the checks

```
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

pytest                         # Tests
ruff check .                   # Code quality
ruff format --check .
mypy
bandit -r raffle               # Security
pip-audit --skip-editable
```

GitHub Actions runs the same commands on every push and pull request.
The three builds are in `.github/workflows`.
