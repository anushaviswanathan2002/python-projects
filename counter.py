"""A small counter application.

Run this module directly to use an interactive command-line counter:

    python counter.py
"""

from __future__ import annotations


class Counter:
    """A simple integer counter."""

    def __init__(self, initial_value: int = 0) -> None:
        self.value = initial_value

    def increment(self, amount: int = 1) -> int:
        """Increase the counter by amount and return the new value."""
        self.value += amount
        return self.value

    def decrement(self, amount: int = 1) -> int:
        """Decrease the counter by amount and return the new value."""
        self.value -= amount
        return self.value

    def reset(self) -> int:
        """Reset the counter to zero and return the new value."""
        self.value = 0
        return self.value


def run_cli() -> None:
    """Run a small interactive command-line counter app."""
    counter = Counter()

    print("Counter App")
    print("Commands: +, -, reset, show, quit")

    while True:
        command = input("counter> ").strip().lower()

        if command in {"quit", "q", "exit"}:
            print("Goodbye!")
            break
        if command in {"+", "increment", "inc"}:
            print(counter.increment())
        elif command in {"-", "decrement", "dec"}:
            print(counter.decrement())
        elif command == "reset":
            print(counter.reset())
        elif command == "show":
            print(counter.value)
        else:
            print("Unknown command. Use +, -, reset, show, or quit.")


if __name__ == "__main__":
    run_cli()
