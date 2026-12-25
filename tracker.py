"""Minimal command-line expense tracker."""
import json
import os
import sys
from collections import defaultdict

DB = os.path.join(os.path.dirname(__file__), "expenses.json")


def load():
    return json.load(open(DB)) if os.path.exists(DB) else []


def save(rows):
    json.dump(rows, open(DB, "w"), indent=2)


def add(amount, category, note):
    rows = load()
    rows.append({"amount": float(amount), "category": category, "note": note})
    save(rows)
    print(f"Added {amount} to {category}.")


def report():
    rows = load()
    if not rows:
        print("No expenses yet.")
        return
    totals = defaultdict(float)
    for r in rows:
        totals[r["category"]] += r["amount"]
    print("Category      Total")
    for cat, total in sorted(totals.items(), key=lambda x: -x[1]):
        print(f"{cat:<12} {total:>8.2f}")
    print(f"{'TOTAL':<12} {sum(totals.values()):>8.2f}")


if __name__ == "__main__":
    if len(sys.argv) >= 5 and sys.argv[1] == "add":
        add(sys.argv[2], sys.argv[3], " ".join(sys.argv[4:]))
    elif len(sys.argv) == 2 and sys.argv[1] == "report":
        report()
    else:
        print("Usage: python tracker.py add <amount> <category> <note> | report")
