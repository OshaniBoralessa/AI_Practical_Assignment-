import tkinter as tk
from tkinter import messagebox
from game_state import GameState
from game import get_valid_moves, apply_move, is_game_over, get_winner
from utils import gen_numbers
from ai import AI


BG_MAIN = "#0f172a"
BG_PANEL = "#1e293b"
BG_CARD = "#334155"
TEXT_MAIN = "#f8fafc"
TEXT_SOFT = "#cbd5e1"
ACCENT_BLUE = "#38bdf8"
ACCENT_GREEN = "#22c55e"
ACCENT_RED = "#ef4444"
ACCENT_YELLOW = "#f59e0b"
BTN_COLOR = "#2563eb"
BTN_DISABLED = "#64748b"


class NumberDivisionGameGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Number Division Game")
        self.root.geometry("980x780")
        self.root.configure(bg=BG_MAIN)
        self.root.resizable(True, True)

        self.ai = AI(max_depth=6)
        self.state = None
        self.algorithm = tk.StringVar(value="alpha_beta")
        self.start_player = tk.StringVar(value="human")
        self.start_numbers = []

        self.total_ai_generated = 0
        self.total_ai_evaluated = 0
        self.total_ai_time = 0.0
        self.move_count = 0

        self.build_ui()
        self.new_game_setup()

    def build_ui(self):
        title = tk.Label(
            self.root,
            text="Number Division Game",
            font=("Segoe UI", 24, "bold"),
            bg=BG_MAIN,
            fg=TEXT_MAIN
        )
        title.pack(pady=(10, 3))

        subtitle = tk.Label(
            self.root,
            text="Choose a starting number, choose who starts, then divide by 2, 3, or 4",
            font=("Segoe UI", 11),
            bg=BG_MAIN,
            fg=TEXT_SOFT
        )
        subtitle.pack(pady=(0, 6))

        top_panel = tk.Frame(self.root, bg=BG_PANEL, bd=0, highlightthickness=0)
        top_panel.pack(fill="x", padx=20, pady=5)

        tk.Label(
            top_panel,
            text="AI Algorithm:",
            font=("Segoe UI", 11, "bold"),
            bg=BG_PANEL,
            fg=TEXT_MAIN
        ).pack(side=tk.LEFT, padx=(15, 8), pady=12)

        tk.Radiobutton(
            top_panel,
            text="Minimax",
            variable=self.algorithm,
            value="minimax",
            font=("Segoe UI", 11),
            bg=BG_PANEL,
            fg=TEXT_MAIN,
            selectcolor=BG_CARD,
            activebackground=BG_PANEL,
            activeforeground=TEXT_MAIN
        ).pack(side=tk.LEFT, padx=8)

        tk.Radiobutton(
            top_panel,
            text="Alpha-Beta",
            variable=self.algorithm,
            value="alpha_beta",
            font=("Segoe UI", 11),
            bg=BG_PANEL,
            fg=TEXT_MAIN,
            selectcolor=BG_CARD,
            activebackground=BG_PANEL,
            activeforeground=TEXT_MAIN
        ).pack(side=tk.LEFT, padx=8)

        tk.Label(
            top_panel,
            text="Who starts:",
            font=("Segoe UI", 11, "bold"),
            bg=BG_PANEL,
            fg=TEXT_MAIN
        ).pack(side=tk.LEFT, padx=(20, 8))

        tk.Radiobutton(
            top_panel,
            text="Human",
            variable=self.start_player,
            value="human",
            font=("Segoe UI", 11),
            bg=BG_PANEL,
            fg=TEXT_MAIN,
            selectcolor=BG_CARD,
            activebackground=BG_PANEL,
            activeforeground=TEXT_MAIN
        ).pack(side=tk.LEFT, padx=6)

        tk.Radiobutton(
            top_panel,
            text="Computer",
            variable=self.start_player,
            value="computer",
            font=("Segoe UI", 11),
            bg=BG_PANEL,
            fg=TEXT_MAIN,
            selectcolor=BG_CARD,
            activebackground=BG_PANEL,
            activeforeground=TEXT_MAIN
        ).pack(side=tk.LEFT, padx=6)

        self.new_game_button = tk.Button(
            top_panel,
            text="New Game",
            font=("Segoe UI", 11, "bold"),
            bg=ACCENT_GREEN,
            fg="white",
            activebackground="#16a34a",
            activeforeground="white",
            relief="flat",
            padx=16,
            pady=6,
            command=self.new_game_setup
        )
        self.new_game_button.pack(side=tk.RIGHT, padx=15, pady=10)

        self.start_frame = tk.LabelFrame(
            self.root,
            text="Starting Numbers",
            font=("Segoe UI", 12, "bold"),
            bg=BG_PANEL,
            fg=TEXT_MAIN,
            padx=12,
            pady=12
        )
        self.start_frame.pack(fill="x", padx=20, pady=6)

        middle_frame = tk.Frame(self.root, bg=BG_MAIN)
        middle_frame.pack(fill="both", expand=True, padx=20, pady=4)

        left_side = tk.Frame(middle_frame, bg=BG_MAIN)
        left_side.pack(side=tk.LEFT, fill="both", expand=True, padx=(0, 10))

        right_side = tk.Frame(middle_frame, bg=BG_MAIN)
        right_side.pack(side=tk.RIGHT, fill="y", padx=(10, 0))

        state_frame = tk.LabelFrame(
            left_side,
            text="Game State",
            font=("Segoe UI", 12, "bold"),
            bg=BG_PANEL,
            fg=TEXT_MAIN,
            padx=15,
            pady=12
        )
        state_frame.pack(fill="x", pady=(0, 8))

        self.number_label = self.make_info_label(state_frame, "Current Number: -", 16, True)
        self.number_label.pack(anchor="w", pady=4)

        self.turn_label = self.make_info_label(state_frame, "Turn: -", 14, True)
        self.turn_label.pack(anchor="w", pady=4)

        score_frame = tk.Frame(left_side, bg=BG_MAIN)
        score_frame.pack(fill="x", pady=(0, 8))

        self.player_score_card = self.make_score_card(score_frame, "Player Score", "0", ACCENT_BLUE)
        self.player_score_card.pack(side=tk.LEFT, fill="both", expand=True, padx=(0, 8))

        self.ai_score_card = self.make_score_card(score_frame, "Computer Score", "0", ACCENT_RED)
        self.ai_score_card.pack(side=tk.LEFT, fill="both", expand=True, padx=(8, 0))

        self.player_score_value = self.player_score_card.score_value
        self.ai_score_value = self.ai_score_card.score_value

        move_frame = tk.LabelFrame(
            left_side,
            text="Moves",
            font=("Segoe UI", 12, "bold"),
            bg=BG_PANEL,
            fg=TEXT_MAIN,
            padx=15,
            pady=12
        )
        move_frame.pack(fill="x", pady=(0, 8))

        self.btn_div2 = self.make_move_button(move_frame, "Divide by 2", lambda: self.human_move(2))
        self.btn_div2.grid(row=0, column=0, padx=8, pady=8)

        self.btn_div3 = self.make_move_button(move_frame, "Divide by 3", lambda: self.human_move(3))
        self.btn_div3.grid(row=0, column=1, padx=8, pady=8)

        self.btn_div4 = self.make_move_button(move_frame, "Divide by 4", lambda: self.human_move(4))
        self.btn_div4.grid(row=0, column=2, padx=8, pady=8)

        status_frame = tk.LabelFrame(
            left_side,
            text="Status",
            font=("Segoe UI", 12, "bold"),
            bg=BG_PANEL,
            fg=TEXT_MAIN,
            padx=15,
            pady=12,
            height=200
        )
        status_frame.pack(fill="both", expand=True)
        status_frame.pack_propagate(False)

        self.status_label = tk.Label(
            status_frame,
            text="",
            font=("Segoe UI", 11, "bold"),
            bg=BG_PANEL,
            fg=ACCENT_YELLOW,
            justify="left",
            wraplength=540
        )
        self.status_label.pack(anchor="w", pady=(0, 8))

        self.stats_label = tk.Label(
            status_frame,
            text="",
            font=("Consolas", 10),
            bg=BG_PANEL,
            fg=TEXT_SOFT,
            justify="left"
        )
        self.stats_label.pack(anchor="w")

        log_frame = tk.LabelFrame(
            right_side,
            text="Move Log",
            font=("Segoe UI", 12, "bold"),
            bg=BG_PANEL,
            fg=TEXT_MAIN,
            padx=10,
            pady=10,
            height=520,
            width=320
        )
        log_frame.pack(fill="y", expand=False)
        log_frame.pack_propagate(False)

        self.log_text = tk.Text(
            log_frame,
            width=32,
            height=20,
            font=("Consolas", 10),
            bg="#0b1120",
            fg="#e2e8f0",
            insertbackground="white",
            relief="flat",
            wrap="word",
            state="disabled"
        )
        self.log_text.pack(fill="both", expand=True)

    def make_info_label(self, parent, text, size=12, bold=False):
        return tk.Label(
            parent,
            text=text,
            font=("Segoe UI", size, "bold" if bold else "normal"),
            bg=BG_PANEL,
            fg=TEXT_MAIN
        )

    def make_score_card(self, parent, title, value, color):
        frame = tk.Frame(parent, bg=BG_CARD, padx=20, pady=12)

        title_label = tk.Label(
            frame,
            text=title,
            font=("Segoe UI", 12, "bold"),
            bg=BG_CARD,
            fg=TEXT_SOFT
        )
        title_label.pack()

        score_value = tk.Label(
            frame,
            text=value,
            font=("Segoe UI", 24, "bold"),
            bg=BG_CARD,
            fg=color
        )
        score_value.pack(pady=(6, 0))

        frame.score_value = score_value
        return frame

    def make_move_button(self, parent, text, command):
        return tk.Button(
            parent,
            text=text,
            width=15,
            height=2,
            font=("Segoe UI", 11, "bold"),
            bg=BTN_COLOR,
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            command=command
        )

    def new_game_setup(self):
        self.start_numbers = gen_numbers()
        self.state = None
        self.total_ai_generated = 0
        self.total_ai_evaluated = 0
        self.total_ai_time = 0.0
        self.move_count = 0

        self.status_label.config(text="Choose one starting number to begin.", fg=ACCENT_YELLOW)
        self.stats_label.config(text="")
        self.clear_log()

        for widget in self.start_frame.winfo_children():
            widget.destroy()

        for num in self.start_numbers:
            btn = tk.Button(
                self.start_frame,
                text=str(num),
                width=11,
                height=2,
                font=("Segoe UI", 11, "bold"),
                bg=ACCENT_BLUE,
                fg="white",
                activebackground="#0284c7",
                activeforeground="white",
                relief="flat",
                command=lambda n=num: self.start_game(n)
            )
            btn.pack(side=tk.LEFT, padx=6, pady=6)

        self.disable_move_buttons()
        self.update_display_initial()
        self.log("New game created.")
        self.log(f"Generated numbers: {', '.join(str(x) for x in self.start_numbers)}")

    def start_game(self, start_number):
        turn = 1 if self.start_player.get() == "human" else 2
        self.state = GameState(start_number, 0, 0, turn)

        starter = "Human" if turn == 1 else "Computer"
        self.status_label.config(
            text=f"Game started with {start_number}. {starter} begins.",
            fg=ACCENT_YELLOW
        )
        self.log(f"Starting number selected: {start_number}")
        self.log(f"Algorithm: {'Alpha-Beta' if self.algorithm.get() == 'alpha_beta' else 'Minimax'}")
        self.log(f"Starter: {starter}")

        self.update_display()
        self.update_move_buttons()

        if self.state.turn == 2:
            self.root.after(500, self.ai_move)

    def update_display_initial(self):
        self.number_label.config(text="Current Number: -")
        self.turn_label.config(text="Turn: -", fg=TEXT_MAIN)
        self.player_score_value.config(text="0")
        self.ai_score_value.config(text="0")

    def update_display(self):
        if self.state is None:
            return

        self.number_label.config(text=f"Current Number: {self.state.number}")
        self.player_score_value.config(text=str(self.state.pl1_score))
        self.ai_score_value.config(text=str(self.state.pl2_score))

        if self.state.turn == 1:
            self.turn_label.config(text="Turn: Human", fg=ACCENT_BLUE)
        else:
            self.turn_label.config(text="Turn: Computer", fg=ACCENT_RED)

    def enable_move_buttons(self, valid_moves):
        self.btn_div2.config(
            state=tk.NORMAL if 2 in valid_moves else tk.DISABLED,
            bg=BTN_COLOR if 2 in valid_moves else BTN_DISABLED
        )
        self.btn_div3.config(
            state=tk.NORMAL if 3 in valid_moves else tk.DISABLED,
            bg=BTN_COLOR if 3 in valid_moves else BTN_DISABLED
        )
        self.btn_div4.config(
            state=tk.NORMAL if 4 in valid_moves else tk.DISABLED,
            bg=BTN_COLOR if 4 in valid_moves else BTN_DISABLED
        )

    def disable_move_buttons(self):
        self.btn_div2.config(state=tk.DISABLED, bg=BTN_DISABLED)
        self.btn_div3.config(state=tk.DISABLED, bg=BTN_DISABLED)
        self.btn_div4.config(state=tk.DISABLED, bg=BTN_DISABLED)

    def update_move_buttons(self):
        if self.state is None:
            self.disable_move_buttons()
            return

        if is_game_over(self.state):
            self.end_game()
            return

        valid_moves = get_valid_moves(self.state)

        if self.state.turn == 1:
            self.enable_move_buttons(valid_moves)
            self.status_label.config(
                text=f"Your turn. Valid moves: {', '.join(map(str, valid_moves))}",
                fg=ACCENT_YELLOW
            )
        else:
            self.disable_move_buttons()
            self.status_label.config(text="Computer is thinking...", fg=ACCENT_YELLOW)

    def human_move(self, divisor):
        if self.state is None or self.state.turn != 1:
            return

        old_number = self.state.number
        old_p1 = self.state.pl1_score
        old_p2 = self.state.pl2_score

        self.state = apply_move(self.state, divisor)
        self.move_count += 1

        self.log(
            f"Move {self.move_count}: Human divided {old_number} by {divisor} -> {self.state.number} "
            f"| Score {old_p1}:{old_p2} -> {self.state.pl1_score}:{self.state.pl2_score}"
        )

        self.update_display()

        if is_game_over(self.state):
            self.end_game()
        else:
            self.update_move_buttons()
            if self.state.turn == 2:
                self.root.after(500, self.ai_move)

    def ai_move(self):
        if self.state is None or self.state.turn != 2:
            return

        old_number = self.state.number
        old_p1 = self.state.pl1_score
        old_p2 = self.state.pl2_score

        if self.algorithm.get() == "minimax":
            move, gen_nodes, eval_nodes, elapsed = self.ai.get_best_move_minimax(self.state)
            algo_name = "Minimax"
        else:
            move, gen_nodes, eval_nodes, elapsed = self.ai.get_best_move_alpha_beta(self.state)
            algo_name = "Alpha-Beta"

        self.total_ai_generated += gen_nodes
        self.total_ai_evaluated += eval_nodes
        self.total_ai_time += elapsed

        if move is None:
            valid_moves = get_valid_moves(self.state)
            if not valid_moves:
                self.end_game()
                return
            move = valid_moves[0]

        self.state = apply_move(self.state, move)
        self.move_count += 1

        self.log(
            f"Move {self.move_count}: Computer divided {old_number} by {move} -> {self.state.number} "
            f"| Score {old_p1}:{old_p2} -> {self.state.pl1_score}:{self.state.pl2_score} "
            f"| {algo_name}, generated={gen_nodes}, evaluated={eval_nodes}, time={elapsed:.4f}s"
        )

        self.status_label.config(
            text=f"Computer chose ÷{move} using {algo_name}",
            fg=ACCENT_YELLOW
        )
        self.stats_label.config(
            text=(
                f"Last AI move: {algo_name}\n"
                f"Generated this move: {gen_nodes}\n"
                f"Evaluated this move: {eval_nodes}\n"
                f"Time this move: {elapsed:.4f} s\n"
                f"Total generated: {self.total_ai_generated}\n"
                f"Total evaluated: {self.total_ai_evaluated}\n"
                f"Total AI time: {self.total_ai_time:.4f} s"
            )
        )

        self.update_display()

        if is_game_over(self.state):
            self.end_game()
        else:
            self.update_move_buttons()

    def end_game(self):
        self.disable_move_buttons()

        if self.state is None:
            return

        winner = get_winner(self.state)

        if winner == 1:
            result_text = f"Human wins!\n(Human: {self.state.pl1_score} vs Computer: {self.state.pl2_score})"
            result_color = ACCENT_GREEN
        elif winner == 2:
            result_text = f"Computer wins!\n(Human: {self.state.pl1_score} vs Computer: {self.state.pl2_score})"
            result_color = ACCENT_RED
        else:
            result_text = f"It's a draw!\n(Human: {self.state.pl1_score} vs Computer: {self.state.pl2_score})"
            result_color = ACCENT_YELLOW

        self.status_label.config(text=result_text, fg=result_color)
        self.stats_label.config(
            text=(
                f"Game finished\n"
                f"Total generated: {self.total_ai_generated}\n"
                f"Total evaluated: {self.total_ai_evaluated}\n"
                f"Total AI time: {self.total_ai_time:.4f} s"
            )
        )

        self.log("Game over.")
        self.log(
            f"Final number: {self.state.number} | Final score Human {self.state.pl1_score} : Computer {self.state.pl2_score}"
        )
        self.log(result_text)

        messagebox.showinfo(
            "Game Over",
            f"Final number: {self.state.number}\n\n"
            f"Human score: {self.state.pl1_score}\n"
            f"Computer score: {self.state.pl2_score}\n\n"
            f"{result_text}"
        )

    def log(self, text):
        self.log_text.config(state="normal")
        self.log_text.insert("end", text + "\n")
        self.log_text.see("end")
        self.log_text.config(state="disabled")

    def clear_log(self):
        self.log_text.config(state="normal")
        self.log_text.delete("1.0", "end")
        self.log_text.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = NumberDivisionGameGUI(root)
    root.mainloop()