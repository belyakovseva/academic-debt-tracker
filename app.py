"""Prototype for tracking academic debts (fictional sample data only)."""
from dataclasses import dataclass

@dataclass
class Debt:
    subject: str
    task: str
    completed: bool = False

def outstanding(debts):
    return [debt for debt in debts if not debt.completed]

if __name__ == "__main__":
    debts = [Debt("Mathematics", "Assignment 1"), Debt("Testing", "Report", True)]
    for debt in outstanding(debts):
        print(f"{debt.subject}: {debt.task}")
