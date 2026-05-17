import tkinter as tk
from tkinter import messagebox
import time
import csv
import os
from datetime import datetime
from typing import List, Tuple, Optional

from algorithms.classic import classic_hanoi
from algorithms.constrained import solve_constrained

Move = Tuple[int, int]

PEG_X = [150, 350, 550]
PEG_NAMES = ["A", "B", "C"]
PEG_Y = 330
DISK_H = 22


class HanoiGameApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Towers of Hanoi - Directional Challenge")

        self.canvas = tk.Canvas(
            self.root,
            width=700,
            height=430,
            bg="white"
        )

        self.canvas.grid(
            row=0,
            column=0,
            columnspan=6,
            padx=10,
            pady=10
        )

        tk.Label(
            self.root,
            text="Disks:"
        ).grid(row=1, column=0)

        self.n_var = tk.IntVar(value=4)

        tk.Spinbox(
            self.root,
            from_=3,
            to=8,
            textvariable=self.n_var,
            width=5
        ).grid(row=1, column=1)

        tk.Label(
            self.root,
            text="Level:"
        ).grid(row=1, column=2)

        self.level_var = tk.StringVar(value="Hard")

        tk.OptionMenu(
            self.root,
            self.level_var,
            "Easy",
            "Medium",
            "Hard"
        ).grid(row=1, column=3)

        tk.Button(
            self.root,
            text="Start / Reset",
            command=self.reset_game
        ).grid(row=1, column=4, sticky="ew")

        tk.Button(
            self.root,
            text="Next Step",
            command=self.next_step
        ).grid(row=1, column=5, sticky="ew")

        self.info = tk.Label(
            self.root,
            text="",
            font=("Arial", 12),
            anchor="w",
            justify="left"
        )

        self.info.grid(
            row=2,
            column=0,
            columnspan=6,
            sticky="w",
            padx=10
        )

        self.status = tk.Label(
            self.root,
            text="Click Start / Reset to begin.",
            font=("Arial", 12, "bold")
        )

        self.status.grid(
            row=3,
            column=0,
            columnspan=6,
            sticky="w",
            padx=10,
            pady=5
        )

        self.towers: List[List[int]] = [[], [], []]

        self.selected_peg: Optional[int] = None

        self.start_time: Optional[float] = None

        self.running = False

        self.total_moves = 0
        self.right_moves = 0
        self.left_moves = 0
        self.consecutive_right = 0

        self.auto_moves: List[Move] = []
        self.auto_index = 0

        self.canvas.bind("<Button-1>", self.handle_click)

        self.reset_game()

    def reset_game(self):

        n = self.n_var.get()

        self.towers = [
            list(range(n, 0, -1)),
            [],
            []
        ]

        self.selected_peg = None

        self.start_time = time.time()

        self.running = True

        self.total_moves = 0
        self.right_moves = 0
        self.left_moves = 0
        self.consecutive_right = 0

        self.auto_moves = []
        self.auto_index = 0

        self.draw_all()

        self.update_info()

        self.status.config(
            text="Game started. Click a source peg, then click a target peg."
        )

    def draw_all(self):

        self.canvas.delete("all")

        for i, x in enumerate(PEG_X):

            self.canvas.create_line(
                x,
                PEG_Y,
                x,
                100,
                width=6
            )

            self.canvas.create_text(
                x,
                PEG_Y + 25,
                text=f"Peg {PEG_NAMES[i]}",
                font=("Arial", 12, "bold")
            )

        for peg_index, peg in enumerate(self.towers):

            for level, disk in enumerate(peg):

                self.draw_disk(
                    peg_index,
                    disk,
                    level
                )

    def draw_disk(
        self,
        peg: int,
        disk: int,
        level: int
    ):

        x = PEG_X[peg]

        width = 25 + disk * 18

        y_bottom = PEG_Y - level * DISK_H

        self.canvas.create_rectangle(
            x - width,
            y_bottom - DISK_H,
            x + width,
            y_bottom,
            fill="skyblue",
            outline="black"
        )

        self.canvas.create_text(
            x,
            y_bottom - DISK_H / 2,
            text=str(disk),
            font=("Arial", 10, "bold")
        )

    def get_clicked_peg(
        self,
        x: int
    ) -> Optional[int]:

        distances = [abs(x - px) for px in PEG_X]

        peg = distances.index(min(distances))

        if distances[peg] <= 100:
            return peg

        return None

    def handle_click(self, event):

        if not self.running:
            return

        peg = self.get_clicked_peg(event.x)

        if peg is None:
            return

        if self.selected_peg is None:

            if not self.towers[peg]:

                self.status.config(
                    text="This peg is empty. Select another peg."
                )

                return

            self.selected_peg = peg

            self.status.config(
                text=f"Selected Peg {PEG_NAMES[peg]}. Now choose target peg."
            )

            self.highlight_selected_peg(peg)

            return

        src = self.selected_peg

        dst = peg

        self.selected_peg = None

        if src == dst:

            self.draw_all()

            self.status.config(
                text="Selection cancelled."
            )

            return

        self.try_move(src, dst)

    def highlight_selected_peg(
        self,
        peg: int
    ):

        self.draw_all()

        x = PEG_X[peg]

        self.canvas.create_rectangle(
            x - 100,
            90,
            x + 100,
            PEG_Y + 10,
            outline="red",
            width=3
        )

    def try_move(
        self,
        src: int,
        dst: int
    ):

        if not self.towers[src]:

            self.status.config(
                text="Invalid move: source peg is empty."
            )

            self.draw_all()

            return

        moving_disk = self.towers[src][-1]

        if self.towers[dst] and self.towers[dst][-1] < moving_disk:

            self.status.config(
                text="Invalid move: a larger disk cannot be placed on a smaller disk."
            )

            self.draw_all()

            return

        move_direction = self.get_direction(src, dst)

        level = self.level_var.get()

        if level == "Hard":

            if self.consecutive_right >= 2 and move_direction != "Left":

                self.status.config(
                    text="Hard Mode: You must make a leftward move now."
                )

                self.draw_all()

                return

        self.towers[src].pop()

        self.towers[dst].append(moving_disk)

        self.total_moves += 1

        if move_direction == "Right":

            self.right_moves += 1
            self.consecutive_right += 1

        else:

            self.left_moves += 1
            self.consecutive_right = 0

        self.auto_moves = []
        self.auto_index = 0

        self.draw_all()

        self.update_info()

        if level == "Medium" and self.consecutive_right >= 2:

            self.status.config(
                text="Medium Mode Warning: you should make a leftward move next."
            )

        else:

            self.status.config(
                text=f"Moved disk {moving_disk}: Peg {PEG_NAMES[src]} → Peg {PEG_NAMES[dst]}"
            )

        self.check_win()

    def get_direction(
        self,
        src: int,
        dst: int
    ) -> str:

        if dst > src:
            return "Right"

        return "Left"

    def get_minimum_moves(self) -> int:

        n = self.n_var.get()

        level = self.level_var.get()

        if level == "Easy":
            return len(classic_hanoi(n))

        return len(solve_constrained(n))

    def save_result_to_csv(
        self,
        elapsed: str,
        minimum_moves: int,
        extra_moves: int
    ):

        os.makedirs("data", exist_ok=True)

        file_path = "data/results.csv"

        file_exists = os.path.exists(file_path)

        write_header = True

        if file_exists and os.path.getsize(file_path) > 0:
            write_header = False

        with open(
            file_path,
            mode="a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            if write_header:

                writer.writerow([
                    "Date",
                    "Level",
                    "Disks",
                    "Time",
                    "Total Moves",
                    "Minimum Moves",
                    "Extra Moves",
                    "Right Moves",
                    "Left Moves"
                ])

            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                self.level_var.get(),
                self.n_var.get(),
                elapsed,
                self.total_moves,
                minimum_moves,
                extra_moves,
                self.right_moves,
                self.left_moves
            ])

    def check_win(self):

        n = self.n_var.get()

        goal = list(range(n, 0, -1))

        if self.towers[2] == goal:

            self.running = False

            elapsed = self.get_elapsed_time()

            level = self.level_var.get()

            minimum_moves = self.get_minimum_moves()

            extra_moves = self.total_moves - minimum_moves

            self.save_result_to_csv(
                elapsed,
                minimum_moves,
                extra_moves
            )

            if extra_moves == 0:

                efficiency_text = (
                    "You achieved the minimum number of moves."
                )

            elif extra_moves > 0:

                efficiency_text = (
                    f"You used {extra_moves} more moves than the minimum."
                )

            else:

                efficiency_text = (
                    "You used fewer moves than the calculated minimum."
                )

            messagebox.showinfo(
                "Challenge Complete",
                f"Completed!\n\n"
                f"Time: {elapsed}\n"
                f"Total Moves: {self.total_moves}\n"
                f"Minimum Moves: {minimum_moves}\n"
                f"Extra Moves: {extra_moves}\n"
                f"Right Moves: {self.right_moves}\n"
                f"Left Moves: {self.left_moves}\n"
                f"Level: {level}\n\n"
                f"{efficiency_text}\n\n"
                f"Result saved to data/results.csv"
            )

            self.status.config(
                text=f"Completed in {elapsed} with "
                     f"{self.total_moves} moves."
            )

    def get_elapsed_time(self) -> str:

        if self.start_time is None:
            return "00:00"

        seconds = int(time.time() - self.start_time)

        minutes = seconds // 60

        seconds = seconds % 60

        return f"{minutes:02d}:{seconds:02d}"

    def update_info(self):

        elapsed = self.get_elapsed_time()

        level = self.level_var.get()

        if level == "Easy":

            rule_text = (
                "Rule: Classic Hanoi rules only."
            )

        elif level == "Medium":

            rule_text = (
                "Rule: Every two right moves should "
                "be followed by a left move."
            )

        else:

            rule_text = (
                "Rule: Every two right moves must "
                "be followed by a left move."
            )

        self.info.config(
            text=f"Time: {elapsed}    "
                 f"Moves: {self.total_moves}    "
                 f"Right: {self.right_moves}    "
                 f"Left: {self.left_moves}    "
                 f"Level: {level}\n{rule_text}"
        )

        if self.running:

            self.root.after(
                1000,
                self.update_info
            )

    def next_step(self):

        if not self.running:
            return

        if not self.auto_moves:

            n = self.n_var.get()

            level = self.level_var.get()

            if level == "Easy":

                self.auto_moves = classic_hanoi(n)

            else:

                self.auto_moves = solve_constrained(n)

            self.auto_index = 0

            self.status.config(
                text=f"Step solver ready: {len(self.auto_moves)} moves."
            )

        if self.auto_index >= len(self.auto_moves):

            self.check_win()

            return

        src, dst = self.auto_moves[self.auto_index]

        self.auto_index += 1

        if not self.towers[src]:

            self.status.config(
                text="Step error: source peg is empty."
            )

            return

        disk = self.towers[src].pop()

        self.towers[dst].append(disk)

        direction = self.get_direction(src, dst)

        self.total_moves += 1

        if direction == "Right":

            self.right_moves += 1
            self.consecutive_right += 1

        else:

            self.left_moves += 1
            self.consecutive_right = 0

        self.draw_all()

        self.update_info()

        self.status.config(
            text=f"Step {self.auto_index}/{len(self.auto_moves)}: "
                 f"Peg {PEG_NAMES[src]} → Peg {PEG_NAMES[dst]}"
        )

        self.check_win()

    def mainloop(self):

        self.root.mainloop()


if __name__ == "__main__":

    HanoiGameApp().mainloop()