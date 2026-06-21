import tkinter as tk
from tkinter import messagebox
from sudoku_solver import SudokuSolver

root = tk.Tk()
root.title("Advanced Sudoku Solver")
root.geometry("500x600")

entries = []

for row in range(9):

    row_entries = []

    for col in range(9):

        entry = tk.Entry(
            root,
            width=3,
            font=("Arial", 18),
            justify="center"
        )

        entry.grid(
            row=row,
            column=col,
            padx=2,
            pady=2
        )

        row_entries.append(entry)

    entries.append(row_entries)


def solve_sudoku():

    board = []

    try:

        for row in range(9):

            current_row = []

            for col in range(9):

                value = entries[row][col].get()

                if value == "":
                    current_row.append(0)
                else:
                    current_row.append(int(value))

            board.append(current_row)

        solver = SudokuSolver(board)

        if solver.solve():

            for row in range(9):
                for col in range(9):
                    entries[row][col].delete(0, tk.END)
                    entries[row][col].insert(
                        0,
                        str(board[row][col])
                    )

        else:
            messagebox.showerror(
                "Error",
                "No Solution Exists!"
            )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Only numbers 1-9 allowed"
        )


def clear_board():

    for row in range(9):
        for col in range(9):
            entries[row][col].delete(0, tk.END)


solve_btn = tk.Button(
    root,
    text="Solve Sudoku",
    font=("Arial", 12, "bold"),
    command=solve_sudoku
)

solve_btn.grid(
    row=10,
    column=2,
    columnspan=3,
    pady=20
)

clear_btn = tk.Button(
    root,
    text="Clear",
    font=("Arial", 12, "bold"),
    command=clear_board
)

clear_btn.grid(
    row=11,
    column=2,
    columnspan=3,
    pady=10
)

root.mainloop()