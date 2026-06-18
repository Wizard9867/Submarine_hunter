import tkinter as tk
from tkinter import messagebox
import random

GRID_SIZE = 9
CELL_SIZE = 50

class SubmarineGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Submarine Hunter")

        self.player_row = 4
        self.player_col = 4
        self.direction = "N"

        self.enemy_row = random.randint(0, GRID_SIZE - 1)
        self.enemy_col = random.randint(0, GRID_SIZE - 1)

        while (self.enemy_row, self.enemy_col) == (self.player_row, self.player_col):
            self.enemy_row = random.randint(0, GRID_SIZE - 1)
            self.enemy_col = random.randint(0, GRID_SIZE - 1)

        self.torpedoes = 3
        self.sonar_contact = None

        self.canvas = tk.Canvas(
            root,
            width=GRID_SIZE * CELL_SIZE,
            height=GRID_SIZE * CELL_SIZE,
            bg="lightblue"
        )
        self.canvas.pack()

        self.info = tk.Label(
            root,
            text="Direction: N | Torpedoes: 3",
            font=("Arial", 12)
        )
        self.info.pack()

        controls = tk.Frame(root)
        controls.pack(pady=10)

        tk.Button(controls, text="↑", width=5,
                  command=lambda: self.move("N")).grid(row=0, column=1)

        tk.Button(controls, text="←", width=5,
                  command=lambda: self.move("W")).grid(row=1, column=0)

        tk.Button(controls, text="↓", width=5,
                  command=lambda: self.move("S")).grid(row=1, column=1)

        tk.Button(controls, text="→", width=5,
                  command=lambda: self.move("E")).grid(row=1, column=2)

        actions = tk.Frame(root)
        actions.pack(pady=10)

        tk.Button(actions, text="Sonar Scan",
                  command=self.sonar_scan).grid(row=0, column=0, padx=5)

        tk.Button(actions, text="Fire Torpedo",
                  command=self.fire_torpedo).grid(row=0, column=1, padx=5)

        self.draw_board()

    def draw_board(self):
        self.canvas.delete("all")

        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                x1 = col * CELL_SIZE
                y1 = row * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE

                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill="lightblue",
                    outline="white"
                )

        # Player submarine
        x = self.player_col * CELL_SIZE + CELL_SIZE // 2
        y = self.player_row * CELL_SIZE + CELL_SIZE // 2

        self.canvas.create_oval(
            x - 15, y - 15,
            x + 15, y + 15,
            fill="red"
        )

        self.canvas.create_text(
            x, y,
            text="P",
            fill="white",
            font=("Arial", 12, "bold")
        )

        # Sonar marker
        if self.sonar_contact:
            sr, sc = self.sonar_contact

            sx = sc * CELL_SIZE + CELL_SIZE // 2
            sy = sr * CELL_SIZE + CELL_SIZE // 2

            self.canvas.create_text(
                sx,
                sy,
                text="?",
                font=("Arial", 20, "bold"),
                fill="yellow"
            )

        self.info.config(
            text=f"Direction: {self.direction} | Torpedoes: {self.torpedoes}"
        )

    def move(self, direction):
        self.direction = direction

        if direction == "N" and self.player_row > 0:
            self.player_row -= 1

        elif direction == "S" and self.player_row < GRID_SIZE - 1:
            self.player_row += 1

        elif direction == "W" and self.player_col > 0:
            self.player_col -= 1

        elif direction == "E" and self.player_col < GRID_SIZE - 1:
            self.player_col += 1

        self.enemy_move()
        self.draw_board()

    def sonar_scan(self):
        distance = abs(self.player_row - self.enemy_row) + \
                   abs(self.player_col - self.enemy_col)

        if distance <= 3:
            self.sonar_contact = (self.enemy_row, self.enemy_col)

            messagebox.showinfo(
                "Sonar",
                f"Contact detected!\nEnemy at ({self.enemy_row}, {self.enemy_col})"
            )
        else:
            self.sonar_contact = None

            messagebox.showinfo(
                "Sonar",
                "No enemy detected nearby!"
            )

        self.draw_board()

    def fire_torpedo(self):
        if self.torpedoes == 0:
            messagebox.showwarning(
                "Out of Torpedoes",
                "No torpedoes remaining!"
            )
            return

        self.torpedoes -= 1

        hit = False

        if self.direction == "N":
            hit = (
                self.enemy_col == self.player_col and
                self.enemy_row < self.player_row
            )

        elif self.direction == "S":
            hit = (
                self.enemy_col == self.player_col and
                self.enemy_row > self.player_row
            )

        elif self.direction == "E":
            hit = (
                self.enemy_row == self.player_row and
                self.enemy_col > self.player_col
            )

        elif self.direction == "W":
            hit = (
                self.enemy_row == self.player_row and
                self.enemy_col < self.player_col
            )

        if hit:
            messagebox.showinfo(
                "Direct Hit!",
                "ITS A HIT CAPTAIN!!!!"
            )

            self.canvas.create_text(
                GRID_SIZE * CELL_SIZE // 2,
                GRID_SIZE * CELL_SIZE // 2,
                text="MISSION ACCOMPLISHED",
                font=("Arial", 20, "bold"),
                fill="green"
            )

            return

        messagebox.showwarning(
            "Miss",
            "We missed captain!!"
        )

        self.enemy_move()
        self.draw_board()

    def enemy_move(self):
        moves = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1),
            (0, 0)
        ]

        dr, dc = random.choice(moves)

        nr = self.enemy_row + dr
        nc = self.enemy_col + dc

        if 0 <= nr < GRID_SIZE:
            self.enemy_row = nr

        if 0 <= nc < GRID_SIZE:
            self.enemy_col = nc


root = tk.Tk()
game = SubmarineGame(root)
root.mainloop()
