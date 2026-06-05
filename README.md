# Grade-Scenario-Simulator

Estimates how future grades could change a German-scale weighted GPA.

## Features

- Reads a small local data file.
- Prints a useful summary in the terminal.
- Keeps the code in one main script so it is easy to inspect.
- Includes a tiny test runner for the important behavior.

## Installation

1. Install Python 3.10 or newer.
2. Clone this repository.
3. Run the command from the project folder.

No external packages are required.

## Usage

```bash
python grade_scenario_simulator.py data/current_grades.csv --future-credits 6 --future-grade 1.3
```

## Example

```text
Current GPA: 2.00 | Scenario GPA: 1.82
```

## Notes

This keeps grade planning concrete by showing how credit weight changes the final average.

## Quick test

```bash
python tests/run_tests.py
```
