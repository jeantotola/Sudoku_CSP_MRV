# Optimized Sudoku Solver (CSP)

This project implements an advanced Sudoku solver using **Constraint Satisfaction Problem (CSP)** techniques. Instead of a simple brute-force approach, this agent uses logic-based heuristics to prune the search space and solve even "Expert" level puzzles.

## Heuristics and Techniques

* **Backtracking Search**: A depth-first search that explores possible values for empty cells.
* **MRV (Minimum Remaining Values)**: A heuristic that selects the cell with the fewest remaining valid options first, drastically reducing the search tree.
* **Constraint Propagation**: Every time a value is set, the domains of all 20 neighboring cells (row, column, and 3x3 block) are automatically updated.
* **Singleton Identification**: If a cell's domain is reduced to a single possible value, the algorithm fills it automatically and triggers a cascade of further deductions.

## Efficiency
By combining **Forward Checking** with the **MRV heuristic**, the solver identifies dead-ends early (Pruning), making it significantly faster than standard recursive solvers.