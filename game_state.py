class GameState:
    def __init__(self, number, pl1_score=0, pl2_score=0, turn=1, children=None):
        self.number = number
        self.pl1_score = pl1_score
        self.pl2_score = pl2_score
        self.turn = turn  # 1 = human, 2 = computer
        self.children = children if children is not None else []

    def copy(self):
        return GameState(
            number=self.number,
            pl1_score=self.pl1_score,
            pl2_score=self.pl2_score,
            turn=self.turn
        )

    def evaluate(self):
        return self.pl2_score - self.pl1_score

    def __repr__(self):
        return (
            f"GameState(number={self.number}, "
            f"pl1_score={self.pl1_score}, "
            f"pl2_score={self.pl2_score}, "
            f"turn={self.turn})"
        )