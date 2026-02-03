import numpy as np

class Sudoku:
    """A Sudoku solver using Constraint Satisfaction Problem (CSP) techniques,
    Minimum Remaining Values (MRV) heuristic, and Constraint Propagation."""

    def __init__(self, board, domains=None):
        """Creates copies of the board and of the currently available domain. If it is the
        first time running, creates a 3D array that stores the domain values."""
        self.board = board.copy()
        # if no domain is provided, initializes a boolean array for numbers 1-9
        if domains is not None:
            self.domains = domains.copy()
        else:
            # index 0 is ignored for easier mapping (index 1 = number 1)
            self.domains = np.array([[([True] * 10) for _ in range(9)] for _ in range(9)])

        # tracks coordinates of all empty cells (value 0)
        self.empty_cells = {(row, col) for row in range(9) for col in range(9) if self.board[row, col] == 0}

    def check_state(self):
        """
        Validates the current board state by checking rows, columns, and 3x3 blocks.
        Returns True if no conflicts are found, False otherwise.
        """
        for i in range(9):
            # checks row i
            row = self.board[i, :]
            r_nums = row[row != 0]
            if len(r_nums) != len(set(r_nums)): return False

            # checks column i
            column = self.board[:, i]
            c_nums = column[column != 0]
            if len(c_nums) != len(set(c_nums)): return False

            # checks 3x3 block i
            first_row, first_col = (i // 3) * 3, (i % 3) * 3
            block = self.board[first_row:first_row + 3, first_col:first_col + 3].flatten()
            b_nums = block[block != 0]
            if len(b_nums) != len(set(b_nums)): return False

        return True

    def get_neighbours(self, row, col):
        """Identifies all 20 cells sharing the same row, column, or 3x3 block. Used for
        constraint propagation whenever a cell value is set."""
        neighbours = set()
        for i in range(9):
            # row neighbours
            neighbours.add((row, i))
            # column neighbours
            neighbours.add((i, col))

        # block neighbours
        first_row, first_col = (row // 3) * 3, (col // 3) * 3
        for i in range(first_row, first_row + 3):
            for j in range(first_col, first_col + 3):
                neighbours.add((i, j))

        # removes the cell itself
        neighbours.remove((row, col))
        return neighbours

    def propagate_restrictions(self, row, col, val):
        """
        Updates the domains of neighbouring cells after a value is set.
        Implements singleton identification to trigger further propagation.
        Returns False if a domain becomes empty, indicating an invalid branch.
        """
        neighbours = self.get_neighbours(row, col)
        singletons = []

        for each in neighbours:
            if each in self.empty_cells:
                domain = self.domains[each[0]][each[1]]

                if domain[val]:
                    # prunes the value from the neighbour's domain
                    domain[val] = False

                    # counts remaining valid values in domain
                    valid_values = [i for i in range(1, 10) if domain[i]]

                    if len(valid_values) == 0:
                        # failure: domain is empty
                        return False

                    if len(valid_values) == 1:
                        # singleton found: this cell now has only one possible value
                        singletons.append((each[0], each[1], valid_values[0]))

        # recursively sets values for all singletons found
        while len(singletons) > 0:
            s_row, s_col, s_val = singletons.pop(0)
            if (s_row, s_col) in self.empty_cells:
                if self.set_value(s_row, s_col, s_val) is None:
                    return False
        return True

    def initialize_domains(self):
        """Prepares the initial domains based on the starting board configuration."""
        fixed_cells = []
        for row in range(9):
            for col in range(9):
                if self.board[row, col] != 0:
                    fixed_cells.append((row, col, self.board[row, col]))
                    # fixed cells have no domain
                    self.domains[row][col][:] = False

        for row, col, val in fixed_cells:
            if not self.propagate_restrictions(row, col, val):
                return False
        return True

    def set_value(self, row, col, val):
        """Updates board, removes cell from empty list, and triggers propagation."""
        self.board[row, col] = val
        self.empty_cells.remove((row, col))

        if self.propagate_restrictions(row, col, val):
            return True
        return None

    def pick_next_cell(self):
        """Selects the next empty cell using the Minimum Remaining Values (MRV) heuristic.
        Prioritizes cells with the fewest remaining valid options in their domain."""
        minimal_count = None
        next_cell = None

        for row, col in self.empty_cells:
            count = sum(1 for val in range(1, 10) if self.domains[row][col][val])

            if minimal_count is None or count < minimal_count:
                minimal_count = count
                next_cell = (row, col)

            # optimization: immediate returns if only 1 option
            if minimal_count == 1:
                return next_cell
        return next_cell

    def backtracking(self):
        """Executes the recursive backtracking search to solve the Sudoku."""
        if not self.empty_cells:
            return True

        row, col = self.pick_next_cell()
        next_values = [val for val in range(1, 10) if self.domains[row][col][val]]

        for val in next_values:
            # creates a new state for the recursive call
            game = Sudoku(self.board, self.domains)
            if game.set_value(row, col, val) is not None:
                if game.backtracking():
                    self.board = game.board
                    self.empty_cells = set()
                    return True
        return False

def sudoku_solver(sudoku):
    """
    Solves a Sudoku puzzle and returns its unique solution.
    Wraps the Sudoku class to include initial/final state validation.
    """
    game = Sudoku(sudoku)

    # checks initial state, initialize domains, solves the puzzle, and makes a final sanity check
    if game.check_state() and game.initialize_domains() and game.backtracking() and game.check_state():
        return game.board
    else:
        # if the game is impossible, returns a -1 matrix
        return np.full((9, 9), -1)