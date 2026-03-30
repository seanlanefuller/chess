import tkinter as tk
from tkinter import messagebox
import threading
import time

class ChessPiece:
    def __init__(self, color, piece_type):
        self.color = color  # 'white' or 'black'
        self.piece_type = piece_type  # 'pawn', 'rook', 'knight', 'bishop', 'queen', 'king'
        self.has_moved = False

    def get_unicode_symbol(self):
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

class ChessGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Chess Game")
        self.root.geometry("600x700")
        
        self.board = ChessBoard()
        self.selected_square = None
        self.valid_moves = []
        self.player_turn = True  # True for black (player), False for white (computer)
        
        self.create_widgets()
        self.update_board()

    def create_widgets(self):
        # Create frame for the chess board
        self.board_frame = tk.Frame(self.root, bg='brown')
        self.board_frame.pack(pady=20)
        
        # Create 8x8 grid of buttons
        self.squares = []
        for row in range(8):
            square_row = []
            for col in range(8):
                # Alternate colors for chess board pattern
                bg_color = '#F0D9B5' if (row + col) % 2 == 0 else '#B58863'
                
                button = tk.Button(
                    self.board_frame,
                    width=2,
                    height=1,
                    bg=bg_color,
                    font=('Arial', 16),
                    command=lambda r=row, c=col: self.square_clicked(r, c)
                )
                button.grid(row=7-row, column=col, padx=1, pady=1)
                square_row.append(button)
            self.squares.append(square_row)
        
        # Add coordinate labels
        # File labels (a-h)
        for col in range(8):
            label = tk.Label(self.board_frame, text=chr(ord('a') + col), font=('Arial', 12))
            label.grid(row=8, column=col)
        
        # Rank labels (1-8)
        for row in range(8):
            label = tk.Label(self.board_frame, text=str(row + 1), font=('Arial', 12))
            label.grid(row=7-row, column=8)
        
        # Status label
        self.status_label = tk.Label(
            self.root,
            text="Your turn (Black)",
            font=('Arial', 14),
            pady=10
        )
        self.status_label.pack()
        
        # New game button
        self.new_game_button = tk.Button(
            self.root,
            text="New Game",
            font=('Arial', 12),
            command=self.new_game
        )
        self.new_game_button.pack(pady=10)

    def update_board(self):
        for row in range(8):
            for col in range(8):
                piece = self.board.get_piece(row, col)
                symbol = piece.get_unicode_symbol() if piece else ''
                
                # Reset colors
                bg_color = '#F0D9B5' if (row + col) % 2 == 0 else '#B58863'
                
                # Highlight selected square
                if self.selected_square == (row, col):
                    bg_color = '#FFD700'  # Gold
                
                # Highlight valid moves
                if (row, col) in self.valid_moves:
                    bg_color = '#90EE90'  # Light green
                
                self.squares[row][col].config(text=symbol, bg=bg_color)

    def square_clicked(self, row, col):
        if not self.player_turn:
            return  # Not player's turn
        
        piece = self.board.get_piece(row, col)
        
        if self.selected_square is None:
            # Select a piece
            if piece and piece.color == 'black':
                self.selected_square = (row, col)
                self.valid_moves = self.board.get_valid_moves(row, col)
                self.update_board()
        else:
            # Try to make a move
            if (row, col) in self.valid_moves:
                # Valid move
                from_row, from_col = self.selected_square
                self.board.make_move(from_row, from_col, row, col)
                self.selected_square = None
                self.valid_moves = []
                self.player_turn = False
                self.status_label.config(text="Computer is thinking...")
                self.update_board()
                
                # Schedule computer move
                self.root.after(1000, self.computer_move)
            else:
                # Invalid move or selecting a new piece
                if piece and piece.color == 'black':
                    self.selected_square = (row, col)
                    self.valid_moves = self.board.get_valid_moves(row, col)
                else:
                    self.selected_square = None
                    self.valid_moves = []
                self.update_board()

    def computer_move(self):
        best_move = get_best_move(self.board)
        if best_move:
            (from_row, from_col), (to_row, to_col) = best_move
            self.board.make_move(from_row, from_col, to_row, to_col)
            
            # Convert to chess notation for display
            from_file = chr(from_col + ord('a'))
            to_file = chr(to_col + ord('a'))
            move_str = f"{from_file}{from_row + 1}{to_file}{to_row + 1}"
            
            self.status_label.config(text=f"Computer played: {move_str}. Your turn (Black)")
        else:
            self.status_label.config(text="Computer has no valid moves!")
        
        self.player_turn = True
        self.update_board()

    def new_game(self):
        self.board = ChessBoard()
        self.selected_square = None
        self.valid_moves = []
        self.player_turn = True
        self.status_label.config(text="Your turn (Black)")
        self.update_board()

def main():
    root = tk.Tk()
    game = ChessGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
