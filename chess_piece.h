#ifndef CHESS_PIECE_H
#define CHESS_PIECE_H

#include <string>

class ChessPiece {
public:
    ChessPiece(std::string color, std::string piece_type);
    std::string get_ascii_symbol() const;
    
    std::string color;
    std::string piece_type;
    bool has_moved;
};

#endif // CHESS_PIECE_H