# The dice example

## What it does
The program lets you roll 5 dice by default; It outputs the values rolled by the dice as well as a total sum.
- [`Die`](src/dice/dice.py): creates a die with a number of sides and an rng; It has a `roll()` method to return a value
- [`Hand`](src/dice/dice.py): has a list of die can return the rolls of those die and `total()`
- [`Main`](src/dice/__main__.py): creates the `Hand`; rolls it and prints the output

## The code

```
def __init__(self, sides: int = 6, rng: random.Random | None = None) -> None:
        if sides < 2:
            raise ValueError(f"a die needs at least 2 sides, got {sides}")
        self.sides = sides
        self._rng = rng or random.Random()
        self.value: int | None = None
```
This initializes the die; The paramaters it can get is a number of `sides` and a `rng`. As a default it has six `sides` and the `rng` is none. During the initialization it then checks for the number of sizes and asserts if `rng` is none; if it is, it uses `random.Random()`. This ensures that a `rng` is used but enables the rng to be specified during initialization. Especially testing does benefit from this.

## Measurements

| Method | Cyclomatic Complexity | Cognitive Complexity |
| --- | ---: | ---: |
| Die.init | 3 | 2 |
| Die.roll | 1 | 0 |
| Hand.init | 3 | 1 |
| Hand.roll | 2 | 0 |
| Hand.total | 3 | 1 |

Cyclomatic complexity describes how long a method takes to execute while Cognitive complexity describes how hard the code is to read. To get these measurements run:
```
uv run poe metrics
```

## Test coverage

![Coverage report of dice.py](img/coverage.png)

*Figure 1. the coverage report for `dice.py`. Every line is green, i.e. every line is run by the tests.*

## Diagrams

### Class diagram

```mermaid
classDiagram
    Die --* Hand
    class Die {
        +int sides
        +int value

        +roll() list
    }
    class Hand {
        +list dice

        +roll() list
        +total() int
    }

```

### Flowchart of `uv run python -m dice`

```mermaid
flowchart LR
    A[call main] --> B[create hand]
    B --> C[roll hand and get values]
    C --> D[print values and total]
```