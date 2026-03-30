CXX = g++
CXXFLAGS = -std=c++17 -Wall -Wextra
TARGET = chess
SRCS = main.cpp chess_board.cpp chess_piece.cpp
OBJS = $(SRCS:.cpp=.o)

$(TARGET): $(OBJS)
	$(CXX) $(OBJS) -o $(TARGET)

%.o: %.cpp
	$(CXX) $(CXXFLAGS) -c $< -o $@

clean:
	del *.o $(TARGET).exe

.PHONY: clean