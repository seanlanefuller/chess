#ifndef CHESS_BOARD_H
#define CHESS_BOARD_H

#include "chess_piece.h"
#include <vector>
#include <memory>
#include <utility>

class ChessBoard {
public:
    ChessBoard();
    void initialize_board();
    bool is_valid_position(int row, int col) const;
    std::shared_ptr<ChessPiece> get_piece(int row, int col) const;
    void make_move(int from_row, int from_col, int to_row, int to_col);
    void display() const;
    std::vector<std::pair<int, int>> get_all_pieces(const std::string& color) const;
    int evaluate_position() const;
    std::vector<std::pair<int, int>> get_valid_moves(int row, int col) const;
    std::shared_ptr<ChessBoard> clone() const;

private:
    std::vector<std::vector<std::shared_ptr<ChessPiece>>> board;
};

#endif // CHESS_BOARD_H