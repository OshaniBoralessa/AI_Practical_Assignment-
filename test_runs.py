from game_state import GameState
from game import get_valid_moves, apply_move, is_game_over, get_winner
from utils import gen_numbers
from ai import AI


def simulate_game(algorithm_name, start_number, starter="human", max_depth=6):
    ai = AI(max_depth=max_depth)
    turn = 1 if starter == "human" else 2
    state = GameState(start_number, 0, 0, turn)

    total_generated = 0
    total_evaluated = 0
    total_time = 0.0

    while not is_game_over(state):
        valid_moves = get_valid_moves(state)
        if not valid_moves:
            break

        if state.turn == 1:
            # Simulated human strategy: choose the first valid move
            move = valid_moves[0]
            state = apply_move(state, move)
        else:
            if algorithm_name == "minimax":
                move, gen_nodes, eval_nodes, elapsed = ai.get_best_move_minimax(state)
            else:
                move, gen_nodes, eval_nodes, elapsed = ai.get_best_move_alpha_beta(state)

            total_generated += gen_nodes
            total_evaluated += eval_nodes
            total_time += elapsed

            if move is None:
                move = valid_moves[0]

            state = apply_move(state, move)

    winner = get_winner(state)
    return winner, total_generated, total_evaluated, total_time


def run_tests():
    algorithms = ["minimax", "alpha_beta"]

    # Use the same 10 starting numbers for both algorithms
    starting_numbers = []
    while len(starting_numbers) < 10:
        for num in gen_numbers():
            if len(starting_numbers) < 10:
                starting_numbers.append(num)

    for algorithm in algorithms:
        human_wins = 0
        computer_wins = 0
        draws = 0
        total_generated = 0
        total_evaluated = 0
        total_time = 0.0

        print(f"\nTesting {algorithm} for 10 games")

        for i in range(10):
            starter = "human" if i % 2 == 0 else "computer"
            start_number = starting_numbers[i]

            winner, gen_nodes, eval_nodes, elapsed = simulate_game(
                algorithm_name=algorithm,
                start_number=start_number,
                starter=starter
            )

            total_generated += gen_nodes
            total_evaluated += eval_nodes
            total_time += elapsed

            if winner == 2:
                computer_wins += 1
            elif winner == 1:
                human_wins += 1
            else:
                draws += 1

            print(
                f"Game {i + 1}: "
                f"start={start_number}, "
                f"starter={starter}, "
                f"winner={winner}, "
                f"generated={gen_nodes}, "
                f"evaluated={eval_nodes}, "
                f"time={elapsed:.6f} s"
            )

        print(f"\nResults for {algorithm}:")
        print(f"Human wins: {human_wins}")
        print(f"Computer wins: {computer_wins}")
        print(f"Draws: {draws}")
        print(f"Total nodes generated: {total_generated}")
        print(f"Average generated: {total_generated / 10:.2f}")
        print(f"Total nodes evaluated: {total_evaluated}")
        print(f"Average evaluated: {total_evaluated / 10:.2f}")
        print(f"Total time: {total_time:.6f} s")
        print(f"Average time: {total_time / 10:.6f} s")


if __name__ == "__main__":
    run_tests()