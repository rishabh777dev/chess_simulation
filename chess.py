import chess
import math

# --- Evaluation function ---
def evaluate_board(board):
    """Simple material balance evaluation."""
    if board.is_checkmate():
        if board.turn:  # White to move but checkmate = Black won
            return -9999
        else:  # Black to move but checkmate = White won
            return 9999
    if board.is_stalemate() or board.is_insufficient_material():
        return 0

    # Piece values
    values = {
        chess.PAWN: 100,
        chess.KNIGHT: 320,
        chess.BISHOP: 330,
        chess.ROOK: 500,
        chess.QUEEN: 900,
        chess.KING: 20000
    }

    score = 0
    for piece_type in values:
        score += len(board.pieces(piece_type, chess.WHITE)) * values[piece_type]
        score -= len(board.pieces(piece_type, chess.BLACK)) * values[piece_type]

    return score

# --- Minimax with alpha-beta pruning ---
def minimax(board, depth, alpha, beta, maximizing):
    if depth == 0 or board.is_game_over():
        return evaluate_board(board), None

    best_move = None
    if maximizing:
        max_eval = -math.inf
        for move in board.legal_moves:
            board.push(move)
            eval, _ = minimax(board, depth - 1, alpha, beta, False)
            board.pop()
            if eval > max_eval:
                max_eval = eval
                best_move = move
            alpha = max(alpha, eval)
            if beta <= alpha:
                break
        return max_eval, best_move
    else:
        min_eval = math.inf
        for move in board.legal_moves:
            board.push(move)
            eval, _ = minimax(board, depth - 1, alpha, beta, True)
            board.pop()
            if eval < min_eval:
                min_eval = eval
                best_move = move
            beta = min(beta, eval)
            if beta <= alpha:
                break
        return min_eval, best_move

def ai_move(board, depth=2):
    """AI chooses a move using minimax."""
    _, move = minimax(board, depth, -math.inf, math.inf, False)  # Black is minimizing
    return move

# --- Pretty print board with Unicode ---
def print_board(board):
    """Pretty print the board like chess with file letters and rank numbers."""
    symbols = {
        "P": "♙", "N": "♘", "B": "♗", "R": "♖", "Q": "♕", "K": "♔",
        "p": "♟", "n": "♞", "b": "♝", "r": "♜", "q": "♛", "k": "♚", ".": "."
    }
    rows = str(board).splitlines()
    print("\n  a b c d e f g h")
    for i, row in enumerate(rows):
        tokens = row.split(' ')
        tokens = [symbols.get(t, t) for t in tokens]
        print(8 - i, " ".join(tokens), 8 - i)
    print("  a b c d e f g h\n")
    


# --- Main Game Loop ---
def play_game():
    board = chess.Board()
    print("Starting Chess Game: You are White (♙♘♖), AI is Black (♟♞♜).")
    print_board(board)

    while not board.is_game_over():
        if board.turn:  # Human (White)
            move_uci = input("Your move (e.g., e2e4): ")
            try:
                move = chess.Move.from_uci(move_uci)
                if move in board.legal_moves:
                    board.push(move)
                else:
                    print("Illegal move, try again.")
                    continue
            except:
                print("Invalid input, use format like e2e4.")
                continue
        else:  # AI (Black)
            print("AI thinking...")
            move = ai_move(board, depth=2)
            if move is None:
                print("AI resigns.")
                break
            board.push(move)
            print(f"AI plays: {move}")

        print_board(board)
        print()

    print("Game over!")
    print("Result:", board.result())

if __name__ == "__main__":
    play_game()
