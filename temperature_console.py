#!/usr/bin/env python3
from typing import List


def calculate_average(temperatures: List[float]) -> float:
    """Return the arithmetic mean of the given temperatures.

    Raises:
        ValueError: If the temperatures list is empty.
    """
    if not temperatures:
        raise ValueError("temperatures must not be empty")
    return sum(temperatures) / len(temperatures)


def classify_relative_to_average(value: float, average: float) -> str:
    """Classify a value as above, below, or equal to the average."""
    if value > average:
        return "above average"
    if value < average:
        return "below average"
    return "equal to average"


def read_temperatures(count: int) -> List[float]:
    """Read 'count' temperatures from stdin, validating numeric input.

    Accepts either dot or comma as decimal separator.
    """
    temperatures: List[float] = []
    for index in range(count):
        while True:
            raw = input(f"Temperature {index + 1}: ").strip()
            try:
                value = float(raw.replace(",", "."))
            except ValueError:
                print("Invalid number, try again (e.g., 21.5).")
                continue
            temperatures.append(value)
            break
    return temperatures


def main() -> None:
    print("Enter 5 temperatures:")
    temperatures = read_temperatures(5)
    average = calculate_average(temperatures)
    print(f"\nAverage temperature: {average:.2f}\n")
    for t in temperatures:
        relation = classify_relative_to_average(t, average)
        print(f"{t:.2f} is {relation}.")


if __name__ == "__main__":
    main()
