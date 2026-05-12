"""
Level 3 - Task 3: N-Queens Problem
-------------------------------------
Solves the N-Queens problem: place N queens on an NxN board
so that no two queens share the same row, column, or diagonal.

Uses backtracking — queens are placed column by column,
and each placement is validated immediately to prune dead ends.
"""


def is_safe(board, row, col, n):
    """
    Check whether placing a queen at (row, col) conflicts
    with any queen already placed in columns 0 .. col-1.

    We check three possible attack directions:
      1. Same row (horizontal)
      2. Upper-left diagonal
      3. Lower-left diagonal
    (We never need to check the same column because we only
     ever place one queen per column.)
    """

    # 1. Check the same row to the left
    for c in range(col):
        if board[row][c] == 1:
            return False

    # 2. Check upper-left diagonal
    r, c = row - 1, col - 1
    while r >= 0 and c >= 0:
        if board[r][c] == 1:
            return False
        r -= 1
        c -= 1

    # 3. Check lower-left diagonal
    r, c = row + 1, col - 1
    while r < n and c >= 0:
        if board[r][c] == 1:
            return False
        r += 1
        c -= 1

    return True  # No conflicts → placement is safe


def solve(board, col, n, solutions):
    """
    Recursive backtracking function.
    Tries to place a queen in every row of the current column.
    If n queens are placed (col == n), a solution is recorded.
    """

    # Base case: all queens have been placed successfully
    if col == n:
        # Record a deep copy of the current board state
        solutions.append([row[:] for row in board])
        return

    # Try placing a queen in each row of the current column
    for row in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1          # Place the queen

            solve(board, col + 1, n, solutions)  # Recurse to the next column

            board[row][col] = 0          # Backtrack: remove the queen


def find_all_solutions(n):
    """
    Create an empty NxN board and kick off the backtracking.
    Returns a list of all valid solutions (each is a 2-D list of 0/1).
    """
    # Initialize the board as all zeros (0 = empty, 1 = queen)
    board = [[0] * n for _ in range(n)]
    solutions = []
    solve(board, 0, n, solutions)
    return solutions


def print_board(board, solution_number):
    """Pretty-print one board solution with Q for queens and . for empty."""
    n = len(board)
    print(f"\n── Solution {solution_number} ──")

    # Column index header
    col_header = "  " + " ".join(str(c) for c in range(n))
    print(col_header)

    for r in range(n):
        row_str = " ".join("Q" if board[r][c] == 1 else "." for c in range(n))
        print(f"{r} {row_str}")


def main():
    print("===== N-Queens Solver =====\n")

    while True:
        try:
            n = int(input("Enter N (board size, e.g. 8): ").strip())
            if n < 1:
                print("N must be at least 1.")
                continue
            break
        except ValueError:
            print("Please enter a valid integer.")

    print(f"\nSolving {n}-Queens problem …")
    solutions = find_all_solutions(n)

    total = len(solutions)
    print(f"Found {total} solution(s) for N={n}.\n")

    if total == 0:
        print("No solutions exist for this board size.")
        return

    # Ask how many solutions to display (avoid flooding the terminal for large N)
    try:
        display = int(input(f"How many solutions to display? (1-{total}): ").strip())
        display = max(1, min(display, total))  # Clamp to valid range
    except ValueError:
        display = 1

    for i, board in enumerate(solutions[:display], start=1):
        print_board(board, i)

    print(f"\nDisplayed {display} of {total} total solution(s).")


if __name__ == "__main__":
    main()
