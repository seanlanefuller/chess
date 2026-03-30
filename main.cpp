#include "chess_board.h"
#include <iostream>
#include <string>
#include <limits>
#include <algorithm>
#include <map>
#include <cctype>

std::pair<std::pair<int, int>, std::pair<int, int>> get_best_move(const ChessBoard& board, int depth = 3);

int minimax(const ChessBoard& board, int depth, int alpha, int beta, bool maximizing_player) {
    if (depth == 0) {
        return board.evaluate_position();
    }

    if (maximizing_player) {
        int max_eval = std::numeric_limits<int>::min();
        auto pieces = board.get_all_pieces("white");
        for (const auto& from_pos : pieces) {
            auto moves = board.get_valid_moves(from_pos.first, from_pos.second);
            for (const auto& to_pos : moves) {
                auto new_board = board.clone();
                new_board->make_move(from_pos.first, from_pos.second, to_pos.first, to_pos.second);
                int eval = minimax(*new_board, depth - 1, alpha, beta, false);
                max_eval = std::max(max_eval, eval);
                alpha = std::max(alpha, eval);
                if (beta <= alpha) {
                    break;
                }
            }
        }
        return max_eval;
    }
    else {
        int min_eval = std::numeric_limits<int>::max();
        auto pieces = board.get_all_pieces("black");
        for (const auto& from_pos : pieces) {
            auto moves = board.get_valid_moves(from_pos.first, from_pos.second);
            for (const auto& to_pos : moves) {
                auto new_board = board.clone();
                new_board->make_move(from_pos.first, from_pos.second, to_pos.first, to_pos.second);
                int eval = minimax(*new_board, depth - 1, alpha, beta, true);
                min_eval = std::min(min_eval, eval);
                beta = std::min(beta, eval);
                if (beta <= alpha) {
                    break;
                }
            }
        }
        return min_eval;
    }
}

std::pair<std::pair<int, int>, std::pair<int, int>> get_best_move(const ChessBoard& board, int depth) {
    int max_eval = std::numeric_limits<int>::min();
    int alpha = std::numeric_limits<int>::min();
    int beta = std::numeric_limits<int>::max();
    std::pair<std::pair<int, int>, std::pair<int, int>> best_move;
    
    auto pieces = board.get_all_pieces("white");
    for (const auto& from_pos : pieces) {
        auto moves = board.get_valid_moves(from_pos.first, from_pos.second);
        for (const auto& to_pos : moves) {
            auto new_board = board.clone();
            new_board->make_move(from_pos.first, from_pos.second, to_pos.first, to_pos.second);
            int eval = minimax(*new_board, depth - 1, alpha, beta, false);
            if (eval > max_eval) {
                max_eval = eval;
                best_move = {from_pos, to_pos};
            }
            alpha = std::max(alpha, eval);
        }
    }
    
    return best_move;
}

bool parse_move(const std::string& move_str, int& from_row, int& from_col, int& to_row, int& to_col) {
    if (move_str.length() != 4) {
        return false;
    }
    
    static const std::map<char, int> col_map = {
        {'a', 0}, {'b', 1}, {'c', 2}, {'d', 3},
        {'e', 4}, {'f', 5}, {'g', 6}, {'h', 7}
    };
    
    auto from_col_it = col_map.find(std::tolower(move_str[0]));
    auto to_col_it = col_map.find(std::tolower(move_str[2]));
    
    if (from_col_it == col_map.end() || to_col_it == col_map.end()) {
        return false;
    }
    
    from_col = from_col_it->second;
    to_col = to_col_it->second;
    from_row = move_str[1] - '1';
    to_row = move_str[3] - '1';
    
    return from_row >= 0 && from_row < 8 && to_row >= 0 && to_row < 8;
}

int main() {
    ChessBoard board;
    std::cout << "\nWelcome to Chess Game!\n";
    std::cout << "Enter moves in the format 'a2b3' (from a2 to b3)\n";
    std::cout << "Enter 'quit' to exit the game\n\n";
    
    std::string move;
    while (true) {
        board.display();
        
        // Player's turn (Black)
        while (true) {
            std::cout << "\nYour move (Black): ";
            std::getline(std::cin, move);
            
            if (move == "quit") {
                return 0;
            }
            
            int from_row, from_col, to_row, to_col;
            if (!parse_move(move, from_row, from_col, to_row, to_col)) {
                std::cout << "Invalid move format. Use format like 'a2b3'\n";
                continue;
            }
            
            auto piece = board.get_piece(from_row, from_col);
            if (!piece || piece->color != "black") {
                std::cout << "Invalid piece selection\n";
                continue;
            }
            
            auto valid_moves = board.get_valid_moves(from_row, from_col);
            if (std::find(valid_moves.begin(), valid_moves.end(),
                         std::make_pair(to_row, to_col)) == valid_moves.end()) {
                std::cout << "Invalid move\n";
                continue;
            }
            
            board.make_move(from_row, from_col, to_row, to_col);
            break;
        }
        
        // Computer's turn (White)
        std::cout << "\nComputer (White) is thinking...\n";
        auto best_move = get_best_move(board);
        if (best_move.first != std::make_pair(-1, -1)) {
            auto [from_pos, to_pos] = best_move;
            board.make_move(from_pos.first, from_pos.second, to_pos.first, to_pos.second);
            char from_file = 'a' + from_pos.second;
            char to_file = 'a' + to_pos.second;
            std::cout << "Computer moves: " << from_file << (from_pos.first + 1)
                     << to_file << (to_pos.first + 1) << '\n';
        }
        else {
            std::cout << "No valid moves available for computer\n";
            break;
        }
    }
    
    return 0;
}