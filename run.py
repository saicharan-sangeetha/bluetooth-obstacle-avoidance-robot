"""Replay the example control inputs and check the expected actions."""
import csv
from pathlib import Path
from src.controller import Mode, decide


def replay(path):
    states = {"yes": True, "no": False, "unknown": None}
    with path.open(encoding="utf-8", newline="") as handle:
        for step, row in enumerate(csv.DictReader(handle), 1):
            mode = Mode(row["mode"])
            action = decide(mode, states[row["blocked"]], row["command"])
            if action != row["expected"]:
                raise ValueError(f"Scenario {step} produced {action}, expected {row['expected']}")
            print(f"{step} {mode.value:6} -> {action}")


if __name__ == "__main__":
    replay(Path(__file__).resolve().parent / "examples" / "scenarios.csv")
