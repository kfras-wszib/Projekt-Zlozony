"""Rysuje wykres spalania sprintu z pliku burndown.csv (kolumny: data,pozostale_sp).

Użycie: python scripts/burndown.py docs/scrum/sprinty/sprint-2
Wymaga: pip install matplotlib
"""

import csv
import sys
from datetime import date
from pathlib import Path

import matplotlib.pyplot as plt


def main(folder: Path) -> None:
    with (folder / "burndown.csv").open(encoding="utf-8") as f:
        rows = [
            (date.fromisoformat(r["data"]), float(r["pozostale_sp"])) for r in csv.DictReader(f)
        ]
    days = [d for d, _ in rows]
    remaining = [sp for _, sp in rows]
    ideal = [remaining[0] - remaining[0] * i / (len(days) - 1) for i in range(len(days))]

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(days, ideal, linestyle="--", color="#9aa4b2", label="Idealna linia")
    ax.plot(days, remaining, marker="o", color="#1f5fbf", label="Pozostałe SP")
    ax.set_title(f"Wykres spalania – {folder.name}")
    ax.set_ylabel("Story points")
    ax.set_ylim(bottom=0)
    ax.grid(alpha=0.3)
    ax.legend()
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(folder / "burndown.png", dpi=150)
    print(f"Zapisano {folder / 'burndown.png'}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
