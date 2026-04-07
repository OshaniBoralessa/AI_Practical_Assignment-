import time
from game import get_valid_moves, apply_move, is_game_over


class AI:
    def __init__(self, max_depth=6):
        self.max_depth = max_depth
        self.nodes_generated = 0
        self.nodes_evaluated = 0

    def reset_nodes(self):
        self.nodes_generated = 0
        self.nodes_evaluated = 0

    def heuristic(self, state):
        score_diff = state.pl2_score - state.pl1_score
        valid_moves = get_valid_moves(state)
        mobility = len(valid_moves)

        future_bonus = 0
        for move in valid_moves:
            result = state.number // move
            if result % 2 == 0:
                future_bonus += 0.5
            else:
                future_bonus += 1.0

        # Strongest factor is score difference; others help tie-breaking
        return score_diff + 0.3 * mobility + 0.2 * future_bonus

    def minimax(self, state, depth, maximizing_player):
        if is_game_over(state) or depth == 0:
            self.nodes_evaluated += 1
            return self.heuristic(state), None

        moves = get_valid_moves(state)
        if not moves:
            self.nodes_evaluated += 1
            return self.heuristic(state), None

        best_move = None

        if maximizing_player:
            max_eval = float("-inf")

            for move in moves:
                child = apply_move(state, move)
                self.nodes_generated += 1

                eval_score, _ = self.minimax(child, depth - 1, False)

                if eval_score > max_eval:
                    max_eval = eval_score
                    best_move = move

            return max_eval, best_move

        else:
            min_eval = float("inf")

            for move in moves:
                child = apply_move(state, move)
                self.nodes_generated += 1

                eval_score, _ = self.minimax(child, depth - 1, True)

                if eval_score < min_eval:
                    min_eval = eval_score
                    best_move = move

            return min_eval, best_move

    def alpha_beta(self, state, depth, alpha, beta, maximizing_player):
        if is_game_over(state) or depth == 0:
            self.nodes_evaluated += 1
            return self.heuristic(state), None

        moves = get_valid_moves(state)
        if not moves:
            self.nodes_evaluated += 1
            return self.heuristic(state), None

        best_move = None

        if maximizing_player:
            max_eval = float("-inf")

            for move in moves:
                child = apply_move(state, move)
                self.nodes_generated += 1

                eval_score, _ = self.alpha_beta(child, depth - 1, alpha, beta, False)

                if eval_score > max_eval:
                    max_eval = eval_score
                    best_move = move

                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    break

            return max_eval, best_move

        else:
            min_eval = float("inf")

            for move in moves:
                child = apply_move(state, move)
                self.nodes_generated += 1

                eval_score, _ = self.alpha_beta(child, depth - 1, alpha, beta, True)

                if eval_score < min_eval:
                    min_eval = eval_score
                    best_move = move

                beta = min(beta, eval_score)
                if beta <= alpha:
                    break

            return min_eval, best_move

    def get_best_move_minimax(self, state):
        self.reset_nodes()
        start_time = time.time()
        _, move = self.minimax(state, self.max_depth, True)
        end_time = time.time()
        return move, self.nodes_generated, self.nodes_evaluated, end_time - start_time

    def get_best_move_alpha_beta(self, state):
        self.reset_nodes()
        start_time = time.time()
        _, move = self.alpha_beta(
            state,
            self.max_depth,
            float("-inf"),
            float("inf"),
            True
        )
        end_time = time.time()
        return move, self.nodes_generated, self.nodes_evaluated, end_time - start_time