class ChessPiece:
    def __init__(self, color, piece_type):
        self.color = color  # 'white' or 'black'
        self.piece_type = piece_type  # 'pawn', 'rook', 'knight', 'bishop', 'queen', 'king'
        self.has_moved = False

    def __str__(self):
        symbols = {
            ('white', 'pawn'): '♙',
            ('white', 'rook'): '♖',
            ('white', 'knight'): '♘',
            ('white', 'bishop'): '♗',
            ('white', 'queen'): '♕',
            ('white', 'king'): '♔',
            ('black', 'pawn'): '♟',
            ('black', 'rook'): '♜',
            ('black', 'knight'): '♞',
            ('black', 'bishop'): '♝',
            ('black', 'queen'): '♛',
            ('black', 'king'): '♚'
        }
        return symbols.get((self.color, self.piece_type), ' ')

    def get_ascii_symbol(self):
        symbols = {
            ('white', 'pawn'): 'P',
            ('white', 'rook'): 'R',
            ('white', 'knight'): 'N',
            ('white', 'bishop'): 'B',
            ('white', 'queen'): 'Q',
            ('white', 'king'): 'K',
            ('black', 'pawn'): 'p',
            ('black', 'rook'): 'r',
            ('black', 'knight'): 'n',
            ('black', 'bishop'): 'b',
            ('black', 'queen'): 'q',
            ('black', 'king'): 'k'
        }
        return symbols.get((self.color, self.piece_type), ' ')

class ChessBoard:
    def __init__(self):
        self.board = [[None for _ in range(8)] for _ in range(8)]
        self.initialize_board()

    def initialize_board(self):
        # Initialize pawns
        for col in range(8):
            self.board[1][col] = ChessPiece('white', 'pawn')
            self.board[6][col] = ChessPiece('black', 'pawn')

        # Initialize other pieces
        piece_order = ['rook', 'knight', 'bishop', 'queen', 'king', 'bishop', 'knight', 'rook']
        for col in range(8):
            self.board[0][col] = ChessPiece('white', piece_order[col])
            self.board[7][col] = ChessPiece('black', piece_order[col])

    def is_valid_position(self, row, col):
        return 0 <= row < 8 and 0 <= col < 8

    def get_piece(self, row, col):
        if not self.is_valid_position(row, col):
            return None
        return self.board[row][col]

    def make_move(self, from_row, from_col, to_row, to_col):
        piece = self.board[from_row][from_col]
        if piece:
            piece.has_moved = True
            self.board[to_row][to_col] = piece
            self.board[from_row][from_col] = None

    def display(self):
        print("   a b c d e f g h")
        print("  ─────────────────")
        for row in range(7, -1, -1):
            print(f"{row + 1}│", end=" ")
            for col in range(8):
                piece = self.board[row][col]
                if piece:
                    print(piece.get_ascii_symbol(), end=" ")
                else:
                    print(".", end=" ")
            print(f"│{row + 1}")
        print("  ─────────────────")
        print("   a b c d e f g h")

    def get_all_pieces(self, color):
        pieces = []
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece and piece.color == color:
                    pieces.append((row, col))
        return pieces

    def evaluate_position(self):
        piece_values = {
            'pawn': 1,
            'knight': 3,
            'bishop': 3,
            'rook': 5,
            'queen': 9,
            'king': 100
        }
        
        score = 0
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece:
                    value = piece_values[piece.piece_type]
                    if piece.color == 'white':
                        score += value
                    else:
                        score -= value
        return score

    def get_valid_moves(self, row, col):
        piece = self.get_piece(row, col)
        if not piece:
            return []

        valid_moves = []
        if piece.piece_type == 'pawn':
            direction = 1 if piece.color == 'white' else -1
            
            # Forward move
            new_row = row + direction
            if self.is_valid_position(new_row, col) and not self.get_piece(new_row, col):
                valid_moves.append((new_row, col))
                
                # Initial two-square move
                if not piece.has_moved:
                    new_row = row + 2 * direction
                    if self.is_valid_position(new_row, col) and not self.get_piece(new_row, col):
                        valid_moves.append((new_row, col))

            # Captures
            for col_offset in [-1, 1]:
                new_col = col + col_offset
                if self.is_valid_position(new_row, new_col):
                    target = self.get_piece(row + direction, new_col)
                    if target and target.color != piece.color:
                        valid_moves.append((row + direction, new_col))

        elif piece.piece_type == 'knight':
            moves = [
                (-2, -1), (-2, 1), (-1, -2), (-1, 2),
                (1, -2), (1, 2), (2, -1), (2, 1)
            ]
            for dr, dc in moves:
                new_row, new_col = row + dr, col + dc
                if self.is_valid_position(new_row, new_col):
                    target = self.get_piece(new_row, new_col)
                    if not target or target.color != piece.color:
                        valid_moves.append((new_row, new_col))

        elif piece.piece_type in ['bishop', 'rook', 'queen']:
            directions = []
            if piece.piece_type in ['bishop', 'queen']:
                directions.extend([(-1, -1), (-1, 1), (1, -1), (1, 1)])
            if piece.piece_type in ['rook', 'queen']:
                directions.extend([(-1, 0), (1, 0), (0, -1), (0, 1)])

            for dr, dc in directions:
                new_row, new_col = row + dr, col + dc
                while self.is_valid_position(new_row, new_col):
                    target = self.get_piece(new_row, new_col)
                    if not target:
                        valid_moves.append((new_row, new_col))
                    elif target.color != piece.color:
                        valid_moves.append((new_row, new_col))
                        break
                    else:
                        break
                    new_row += dr
                    new_col += dc

        elif piece.piece_type == 'king':
            moves = [
                (-1, -1), (-1, 0), (-1, 1),
                (0, -1), (0, 1),
                (1, -1), (1, 0), (1, 1)
            ]
            for dr, dc in moves:
                new_row, new_col = row + dr, col + dc
                if self.is_valid_position(new_row, new_col):
                    target = self.get_piece(new_row, new_col)
                    if not target or target.color != piece.color:
                        valid_moves.append((new_row, new_col))

        return valid_moves

    def clone(self):
        new_board = ChessBoard()
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece:
                    new_piece = ChessPiece(piece.color, piece.piece_type)
                    new_piece.has_moved = piece.has_moved
                    new_board.board[row][col] = new_piece
                else:
                    new_board.board[row][col] = None
        return new_board

def minimax(board, depth, alpha, beta, maximizing_player):
    if depth == 0:
        return board.evaluate_position()

    if maximizing_player:
        max_eval = float('-inf')
        pieces = board.get_all_pieces('white')
        for from_pos in pieces:
            moves = board.get_valid_moves(*from_pos)
            for to_pos in moves:
                new_board = board.clone()
                new_board.make_move(from_pos[0], from_pos[1], to_pos[0], to_pos[1])
                eval = minimax(new_board, depth - 1, alpha, beta, False)
                max_eval = max(max_eval, eval)
                alpha = max(alpha, eval)
                if beta <= alpha:
                    break
        return max_eval
    else:
        min_eval = float('inf')
        pieces = board.get_all_pieces('black')
        for from_pos in pieces:
            moves = board.get_valid_moves(*from_pos)
            for to_pos in moves:
                new_board = board.clone()
                new_board.make_move(from_pos[0], from_pos[1], to_pos[0], to_pos[1])
                eval = minimax(new_board, depth - 1, alpha, beta, True)
                min_eval = min(min_eval, eval)
                beta = min(beta, eval)
                if beta <= alpha:
                    break
        return min_eval

def get_best_move(board, depth=3):
    best_move = None
    max_eval = float('-inf')
    alpha = float('-inf')
    beta = float('inf')
    
    pieces = board.get_all_pieces('white')
    for from_pos in pieces:
        moves = board.get_valid_moves(*from_pos)
        for to_pos in moves:
            new_board = board.clone()
            new_board.make_move(from_pos[0], from_pos[1], to_pos[0], to_pos[1])
            eval = minimax(new_board, depth - 1, alpha, beta, False)
            if eval > max_eval:
                max_eval = eval
                best_move = (from_pos, to_pos)
            alpha = max(alpha, eval)
    
    return best_move

def parse_move(move_str):
    if len(move_str) != 4:
        return None
    
    col_map = {'a': 0, 'b': 1, 'c': 2, 'd': 3, 'e': 4, 'f': 5, 'g': 6, 'h': 7}
    
    from_col = col_map.get(move_str[0].lower())
    from_row = int(move_str[1]) - 1
    to_col = col_map.get(move_str[2].lower())
    to_row = int(move_str[3]) - 1
    
    if None in [from_col, to_col] or not (0 <= from_row < 8 and 0 <= to_row < 8):
        return None
    
    return (from_row, from_col, to_row, to_col)

def main():
    board = ChessBoard()
    print("\nWelcome to Chess Game!")
    print("Enter moves in the format 'a2b3' (from a2 to b3)")
    print("Enter 'quit' to exit the game\n")
    
    while True:
        board.display()
        
        # Player's turn (Black)
        while True:
            move = input("\nYour move (Black): ").strip().lower()
            if move == 'quit' or move == 'q':
                return
            
            parsed_move = parse_move(move)
            if not parsed_move:
                print("Invalid move format. Use format like 'a2b3'")
                continue
                
            from_row, from_col, to_row, to_col = parsed_move
            piece = board.get_piece(from_row, from_col)
            
            if not piece or piece.color != 'black':
                print("Invalid piece selection")
                continue
                
            if (to_row, to_col) not in board.get_valid_moves(from_row, from_col):
                print("Invalid move")
                continue
                
            board.make_move(from_row, from_col, to_row, to_col)
            break
        
        # Computer's turn (White)
        print("\nComputer (White) is thinking...")
        best_move = get_best_move(board)
        if best_move:
            (from_row, from_col), (to_row, to_col) = best_move
            board.make_move(from_row, from_col, to_row, to_col)
            print(f"Computer moves: {chr(from_col + ord('a'))}{from_row + 1}{chr(to_col + ord('a'))}{to_row + 1}")
        else:
            print("No valid moves available for computer")
            break

if __name__ == "__main__":
    main()