"""Rysuje wykres velocity z pliku CSV (kolumny: sprint,zaplanowane_sp,ukonczone_sp).

Użycie: python scripts/velocity.py docs/scrum/velocity.csv
Wymaga: pip install matplotlib
"""

import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt


def main(path: Path) -> None:
    with path.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    sprints = [r["sprint"] for r in rows]
    planned = [float(r["zaplanowane_sp"]) for r in rows]
    done = [float(r["ukonczone_sp"]) for r in rows]
    x = range(len(sprints))

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar([i - 0.2 for i in x], planned, width=0.4, color="#c5d3ea", label="Zaplanowane")
    ax.bar([i + 0.2 for i in x], done, width=0.4, color="#1f5fbf", label="Ukończone")
    ax.set_xticks(list(x), sprints)
    ax.set_ylabel("Story points")
    ax.set_title("Velocity zespołu")
    ax.grid(axis="y", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    out = path.with_name("velocity.png")
    fig.savefig(out, dpi=150)
    print(f"Zapisano {out}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
