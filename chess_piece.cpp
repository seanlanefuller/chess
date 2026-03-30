#include "chess_piece.h"
#include <map>

ChessPiece::ChessPiece(std::string color, std::string piece_type)
    : color(color), piece_type(piece_type), has_moved(false) {}

std::string ChessPiece::get_ascii_symbol() const {
    static const std::map<std::pair<std::string, std::string>, std::string> symbols = {
        {{"white", "pawn"}, "P"},
        {{"white", "rook"}, "R"},
        {{"white", "knight"}, "N"},
        {{"white", "bishop"}, "B"},
        {{"white", "queen"}, "Q"},
        {{"white", "king"}, "K"},
        {{"black", "pawn"}, "p"},
        {{"black", "rook"}, "r"},
        {{"black", "knight"}, "n"},
        {{"black", "bishop"}, "b"},
        {{"black", "queen"}, "q"},
        {{"black", "king"}, "k"}
    };

    auto it = symbols.find({color, piece_type});
    return it != symbols.end() ? it->second : " ";
}