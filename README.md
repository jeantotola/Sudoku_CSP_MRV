# Optimized Sudoku Solver (CSP)

This project implements an advanced Sudoku solver using **Constraint Satisfaction Problem (CSP)** techniques. The agent uses logic-based heuristics to prune the search space.

## Core Logic and Heuristic

* **Backtracking Search**: A Depth-First Search (DFS) algorithm that explores possible values for empty cells.
* **MRV (Minimum Remaining Values)**: a "fail first" heuristic that selects the cell with the fewest remaining valid options, drastically reducing the search tree.
* **Constraint Propagation**: Every time a value is set, the domains of all 20 neighboring cells (row, column, and 3x3 block) are automatically updated.
* **Singleton Identification**: Cells with a domain of size 1 are automatically filled, often triggering a cascade that solves large portions of the board without branching.

## Technical Implementation
* **Efficient Domain Representation**: To maximize performance, domains are represented by a 3D boolean array. For example, if cell (0, 0) has only the digit 1 as a valid possibility, its domain state is: `[0][0][F, T, F, F, F, F, F, F, F, F]`
* **Pruning and Optimality**: The combination of Propagation and MRV allows for the early identification and discarding (pruning) of dead-ends, making it significantly faster than standard recursive solvers.

## Usage

The solver expects a 9x9 NumPy array where empty cells are represented by `0`.

```python
import numpy as np
from sudoku_solver import sudoku_solver

# 0 represents empty cells
puzzle = np.array([
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    # ... rest of the board
])

# a matrix of -1 indicates that the puzzle is unsolvable
print(sudoku_solver(puzzle))