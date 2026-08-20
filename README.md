# Tip Calculator App

A simple desktop tip calculator built with Python's built-in `tkinter` GUI library.

## Features
- Enter a bill amount
- Choose a tip percentage (10%, 15%, or 20%) with one click
- Instantly see the tip amount and total in a popup

## How it works
- The bill entry field uses a `StringVar` with placeholder text ("0.00") that clears on focus and restores if left empty.
- Each tip button runs its own function that validates the input is a real number (using try/except), then calculates the tip and total.
- Results are shown using `messagebox.showinfo`.

## Requirements
- Python 3.x
- `tkinter` (included with most standard Python installations)

## Run it
```bash
python tip_calculator.py
```

## Possible next steps
- Add a custom tip percentage option
- Add bill-splitting between multiple people
- Refactor the three near-identical tip functions into one function that takes a percentage
