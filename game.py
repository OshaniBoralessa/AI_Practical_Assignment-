from game_state import GameState


def get_valid_moves(state):
    moves = []

    if state.number % 2 == 0:
        moves.append(2)
    if state.number % 3 == 0:
        moves.append(3)
    if state.number % 4 == 0:
        moves.append(4)

    return moves


def apply_move(state, divisor):
    if divisor not in get_valid_moves(state):
        raise ValueError("Invalid move")

    new_number = state.number // divisor
    new_pl1_score = state.pl1_score
    new_pl2_score = state.pl2_score

    # If result is even -> opponent loses 1 point
    # If result is odd  -> current player gains 1 point
    if new_number % 2 == 0:
        if state.turn == 1:
            new_pl2_score -= 1
        else:
            new_pl1_score -= 1
    else:
        if state.turn == 1:
            new_pl1_score += 1
        else:
            new_pl2_score += 1

    new_turn = 2 if state.turn == 1 else 1

    return GameState(
        number=new_number,
        pl1_score=new_pl1_score,
        pl2_score=new_pl2_score,
        turn=new_turn
    )


def is_game_over(state):
    return state.number <= 10 or len(get_valid_moves(state)) == 0


def get_winner(state):
    if state.pl1_score > state.pl2_score:
        return 1
    if state.pl2_score > state.pl1_score:
        return 2
    return 0