import random
import tkinter as tk 


class RockPaperScissors:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.resizable(False, False)

        self.choices = ("rock", "paper", "scissors")
        self.player_score = 0
        self.computer_score = 0
        self.ties = 0
        self.rounds_played = 0
        self.round_history = []

        tk.Label(
            root,
            text="Rock Paper Scissors",
            font=("Arial", 18, "bold"),
        ).pack(pady=(15, 5))

        tk.Label(root, text="Choose your move:", font=("Arial", 12)).pack(pady=5)

        buttons = tk.Frame(root)
        buttons.pack(pady=5)
        for choice in self.choices:
            tk.Button(
                buttons,
                text=choice.title(),
                width=10,
                command=lambda move=choice: self.play_round(move),
            ).pack(side=tk.LEFT, padx=4)

        self.result_label = tk.Label(
            root,
            text="",
            font=("Arial", 12),
            justify=tk.CENTER,
        )
        self.result_label.pack(pady=10)

        self.score_label = tk.Label(
            root,
            text=self.score_text(),
            font=("Arial", 12, "bold"),
            justify=tk.CENTER,
        )
        self.score_label.pack(pady=5)

        tk.Label(root, text="Round History:", font=("Arial", 11, "bold")).pack(pady=(8, 2))
        self.history_label = tk.Label(
            root,
            text="No rounds played yet.",
            font=("Arial", 10),
            justify=tk.LEFT,
            width=55,
            anchor="w",
        )
        self.history_label.pack(padx=10)

        controls = tk.Frame(root)
        controls.pack(pady=(10, 15))

        tk.Button(
            controls,
            text="Reset",
            width=10,
            command=self.reset_game,
        ).pack(side=tk.LEFT, padx=4)

        tk.Button(
            controls,
            text="Quit",
            width=10,
            command=root.destroy,
        ).pack(side=tk.LEFT, padx=4)

    def score_text(self):
        return (
            f"Rounds played: {self.rounds_played}\n"
            f"Player wins: {self.player_score}\n"
            f"Computer wins: {self.computer_score}\n"
            f"Ties: {self.ties}"
        )

    def determine_outcome(self, player, computer):
        if player == computer:
            return "tie", "It's a tie!"

        if (player, computer) in (
            ("rock", "scissors"),
            ("paper", "rock"),
            ("scissors", "paper"),
        ):
            return "player", "You win this round!"

        return "computer", "The computer wins this round!"

    def play_round(self, player):
        computer = random.choice(self.choices)
        winner, outcome = self.determine_outcome(player, computer)

        self.rounds_played += 1

        if winner == "tie":
            self.ties += 1
        elif winner == "player":
            self.player_score += 1
        else:
            self.computer_score += 1

        self.result_label.config(
            text=f"You chose {player}; the computer chose {computer}.\n{outcome}"
        )
        self.score_label.config(text=self.score_text())

        if winner == "tie":
            result = "Tie"
        elif winner == "player":
            result = "Player win"
        else:
            result = "Computer win"

        self.round_history.append(
            f"Round {self.rounds_played}: {player.title()} vs {computer.title()} — {result}"
        )
        self.history_label.config(text="\n".join(self.round_history))

    def reset_game(self):
        self.player_score = 0
        self.computer_score = 0
        self.ties = 0
        self.rounds_played = 0
        self.round_history = []

        self.result_label.config(text="")
        self.score_label.config(text=self.score_text())
        self.history_label.config(text="No rounds played yet.")


def main():
    root = tk.Tk()
    RockPaperScissors(root)
    root.mainloop()


if __name__ == "__main__":
    main()
