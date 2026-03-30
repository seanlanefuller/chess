#include "chess_board.h"
#include <iostream>
#include <map>

ChessBoard::ChessBoard() : board(8, std::vector<std::shared_ptr<ChessPiece>>(8)) {
    initialize_board();
}

void ChessBoard::initialize_board() {
    // Initialize pawns
    for (int col = 0; col < 8; ++col) {
        board[1][col] = std::make_shared<ChessPiece>("white", "pawn");
        board[6][col] = std::make_shared<ChessPiece>("black", "pawn");
    }

    // Initialize other pieces
    std::vector<std::string> piece_order = {
        "rook", "knight", "bishop", "queen", "king", "bishop", "knight", "rook"
    };
    
    for (int col = 0; col < 8; ++col) {
        board[0][col] = std::make_shared<ChessPiece>("white", piece_order[col]);
        board[7][col] = std::make_shared<ChessPiece>("black", piece_order[col]);
    }
}

bool ChessBoard::is_valid_position(int row, int col) const {
    return row >= 0 && row < 8 && col >= 0 && col < 8;
}

std::shared_ptr<ChessPiece> ChessBoard::get_piece(int row, int col) const {
    if (!is_valid_position(row, col)) {
        return nullptr;
    }
    return board[row][col];
}

void ChessBoard::make_move(int from_row, int from_col, int to_row, int to_col) {
    auto piece = board[from_row][from_col];
    if (piece) {
        piece->has_moved = true;
        board[to_row][to_col] = piece;
        board[from_row][from_col] = nullptr;
    }
}

void ChessBoard::display() const {
    std::cout << "   a b c d e f g h\n";
    std::cout << "  ─────────────────\n";
    for (int row = 7; row >= 0; --row) {
        std::cout << row + 1 << "│ ";
        for (int col = 0; col < 8; ++col) {
            auto piece = board[row][col];
            if (piece) {
                std::cout << piece->get_ascii_symbol() << " ";
            } else {
                std::cout << ". ";
            }
        }
        std::cout << "│" << row + 1 << "\n";
    }
    std::cout << "  ─────────────────\n";
    std::cout << "   a b c d e f g h\n";
}

std::vector<std::pair<int, int>> ChessBoard::get_all_pieces(const std::string& color) const {
    std::vector<std::pair<int, int>> pieces;
    for (int row = 0; row < 8; ++row) {
        for (int col = 0; col < 8; ++col) {
            auto piece = board[row][col];
            if (piece && piece->color == color) {
                pieces.emplace_back(row, col);
            }
        }
    }
    return pieces;
}

int ChessBoard::evaluate_position() const {
    static const std::map<std::string, int> piece_values = {
        {"pawn", 1},
        {"knight", 3},
        {"bishop", 3},
        {"rook", 5},
        {"queen", 9},
        {"king", 100}
    };
    
    int score = 0;
    for (int row = 0; row < 8; ++row) {
        for (int col = 0; col < 8; ++col) {
            auto piece = board[row][col];
            if (piece) {
                int value = piece_values.at(piece->piece_type);
                score += (piece->color == "white") ? value : -value;
            }
        }
    }
    return score;
}

std::vector<std::pair<int, int>> ChessBoard::get_valid_moves(int row, int col) const {
    std::vector<std::pair<int, int>> valid_moves;
    auto piece = get_piece(row, col);
    if (!piece) {
        return valid_moves;
    }

    if (piece->piece_type == "pawn") {
        int direction = (piece->color == "white") ? 1 : -1;
        
        // Forward move
        int new_row = row + direction;
        if (is_valid_position(new_row, col) && !get_piece(new_row, col)) {
            valid_moves.emplace_back(new_row, col);
            
            // Initial two-square move
            if (!piece->has_moved) {
                new_row = row + 2 * direction;
                if (is_valid_position(new_row, col) && !get_piece(new_row, col)) {
                    valid_moves.emplace_back(new_row, col);
                }
            }
        }

        // Captures
        for (int col_offset : {-1, 1}) {
            int new_col = col + col_offset;
            new_row = row + direction;
            if (is_valid_position(new_row, new_col)) {
                auto target = get_piece(new_row, new_col);
                if (target && target->color != piece->color) {
                    valid_moves.emplace_back(new_row, new_col);
                }
            }
        }
    }
    else if (piece->piece_type == "knight") {
        std::vector<std::pair<int, int>> moves = {
            {-2, -1}, {-2, 1}, {-1, -2}, {-1, 2},
            {1, -2}, {1, 2}, {2, -1}, {2, 1}
        };
        for (const auto& [dr, dc] : moves) {
            int new_row = row + dr;
            int new_col = col + dc;
            if (is_valid_position(new_row, new_col)) {
                auto target = get_piece(new_row, new_col);
                if (!target || target->color != piece->color) {
                    valid_moves.emplace_back(new_row, new_col);
                }
            }
        }
    }
    else if (piece->piece_type == "bishop" || piece->piece_type == "rook" || piece->piece_type == "queen") {
        std::vector<std::pair<int, int>> directions;
        if (piece->piece_type == "bishop" || piece->piece_type == "queen") {
            directions.insert(directions.end(), {{-1, -1}, {-1, 1}, {1, -1}, {1, 1}});
        }
        if (piece->piece_type == "rook" || piece->piece_type == "queen") {
            directions.insert(directions.end(), {{-1, 0}, {1, 0}, {0, -1}, {0, 1}});
        }

        for (const auto& [dr, dc] : directions) {
            int new_row = row + dr;
            int new_col = col + dc;
            while (is_valid_position(new_row, new_col)) {
                auto target = get_piece(new_row, new_col);
                if (!target) {
                    valid_moves.emplace_back(new_row, new_col);
                }
                else {
                    if (target->color != piece->color) {
                        valid_moves.emplace_back(new_row, new_col);
                    }
                    break;
                }
                new_row += dr;
                new_col += dc;
            }
        }
    }
    else if (piece->piece_type == "king") {
        std::vector<std::pair<int, int>> moves = {
            {-1, -1}, {-1, 0}, {-1, 1},
            {0, -1}, {0, 1},
            {1, -1}, {1, 0}, {1, 1}
        };
        for (const auto& [dr, dc] : moves) {
            int new_row = row + dr;
            int new_col = col + dc;
            if (is_valid_position(new_row, new_col)) {
                auto target = get_piece(new_row, new_col);
                if (!target || target->color != piece->color) {
                    valid_moves.emplace_back(new_row, new_col);
                }
            }
        }
    }

    return valid_moves;
}

std::shared_ptr<ChessBoard> ChessBoard::clone() const {
    auto new_board = std::make_shared<ChessBoard>();
    for (int row = 0; row < 8; ++row) {
        for (int col = 0; col < 8; ++col) {
            auto piece = board[row][col];
            if (piece) {
                new_board->board[row][col] = std::make_shared<ChessPiece>(piece->color, piece->piece_type);
                new_board->board[row][col]->has_moved = piece->has_moved;
            }
            else {
                new_board->board[row][col] = nullptr;
            }
        }
    }
    return new_board;
}