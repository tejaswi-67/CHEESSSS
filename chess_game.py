import random
import chess

PIECE_VALUES = {
    chess.PAWN: 1,
    chess.KNIGHT: 3,
    chess.BISHOP: 3,
    chess.ROOK: 5,
    chess.QUEEN: 9,
    chess.KING: 0
}

def evaluate_board(board):
    if board.is_checkmate():
        return -9999 if board.turn == chess.WHITE else 9999
    elif board.is_stalemate() or board.is_insufficient_material():
        return 0

    score = 0
    for piece, value in PIECE_VALUES.items():
        white_pieces = len(board.pieces(piece, chess.WHITE))
        black_pieces = len(board.pieces(piece, chess.BLACK))
        score += value * (white_pieces - black_pieces)
    return score

def get_best_move(board):
    legal_moves = list(board.legal_moves)
    random.shuffle(legal_moves)
    best_score = 99999
    best_move = None

    for move in legal_moves:
        board.push(move)
        try:
            score = evaluate_board(board)
        finally:
            board.pop()

        if score < best_score:
            best_score = score
            best_move = move

    return best_move

board = chess.Board()

while not board.is_game_over():
    print(board.unicode(borders=True,invert_color=True), "\n")

    if board.turn == chess.WHITE:
        while True:
            try:
                user_input = input("Your move: ")
            except EOFError:
                print("\nInput ended.")
                raise SystemExit(0)
            try:
                board.push_san(user_input)
                break
            except ValueError:
                print("Invalid or illegal move. Try again.")
    else:
        move = get_best_move(board)
        print(f"Black plays: {board.san(move)}")
        board.push(move)

print(board.unicode(borders=True, invert_color=True), "\n")
print("Result:", board.result())
