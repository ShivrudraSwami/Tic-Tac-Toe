import math
import random

class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]  # 3x3 board represented as list
        self.current_winner = None
        
    def print_board(self):
        """Print the current state of the board"""
        for row in [self.board[i*3:(i+1)*3] for i in range(3)]:
            print('| ' + ' | '.join(row) + ' |')
            
    def print_board_nums(self):
        """Print board with position numbers for reference"""
        number_board = [[str(i) for i in range(j*3, (j+1)*3)] for j in range(3)]
        for row in number_board:
            print('| ' + ' | '.join(row) + ' |')
            
    def available_moves(self):
        """Return list of available moves (empty positions)"""
        return [i for i, spot in enumerate(self.board) if spot == ' ']
    
    def empty_squares(self):
        """Check if there are empty squares on the board"""
        return ' ' in self.board
    
    def num_empty_squares(self):
        """Return number of empty squares"""
        return self.board.count(' ')
    
    def make_move(self, square, letter):
        """Make a move if valid square"""
        if self.board[square] == ' ':
            self.board[square] = letter
            if self.winner(square, letter):
                self.current_winner = letter
            return True
        return False
    
    def winner(self, square, letter):
        """Check if there's a winner after the last move"""
        # Check row
        row_ind = square // 3
        row = self.board[row_ind*3:(row_ind+1)*3]
        if all([spot == letter for spot in row]):
            return True
            
        # Check column
        col_ind = square % 3
        column = [self.board[col_ind+i*3] for i in range(3)]
        if all([spot == letter for spot in column]):
            return True
            
        # Check diagonals
        if square % 2 == 0:  # Only check diagonals if move was on even square
            diagonal1 = [self.board[i] for i in [0, 4, 8]]  # Top-left to bottom-right
            if all([spot == letter for spot in diagonal1]):
                return True
            diagonal2 = [self.board[i] for i in [2, 4, 6]]  # Top-right to bottom-left
            if all([spot == letter for spot in diagonal2]):
                return True
                
        return False


class Player:
    def __init__(self, letter):
        self.letter = letter
        
    def get_move(self, game):
        """Get the next move - to be overridden by subclasses"""
        pass


class HumanPlayer(Player):
    def __init__(self, letter):
        super().__init__(letter)
        
    def get_move(self, game):
        """Get move from human player"""
        valid_square = False
        val = None
        while not valid_square:
            square = input(f"{self.letter}'s turn. Input move (0-8): ")
            try:
                val = int(square)
                if val not in game.available_moves():
                    raise ValueError
                valid_square = True
            except ValueError:
                print("Invalid square. Try again.")
        return val


class AIPlayer(Player):
    def __init__(self, letter):
        super().__init__(letter)
        
    def get_move(self, game):
        """Get AI move using minimax algorithm"""
        if len(game.available_moves()) == 9:
            # If board is empty, choose random corner or center
            square = random.choice([0, 2, 4, 6, 8])
        else:
            # Use minimax to get best move
            square = self.minimax(game, self.letter)['position']
        return square
    
    def minimax(self, state, player):
        """
        Minimax algorithm implementation
        Returns {'position': best_move, 'score': best_score}
        """
        max_player = self.letter  # AI player
        other_player = 'O' if player == 'X' else 'X'
        
        # Base cases
        if state.current_winner == other_player:
            return {'position': None, 
                   'score': 1 * (state.num_empty_squares() + 1) if other_player == max_player 
                   else -1 * (state.num_empty_squares() + 1)}
        elif not state.empty_squares():
            return {'position': None, 'score': 0}  # Tie
            
        if player == max_player:
            best = {'position': None, 'score': -math.inf}  # Maximize
        else:
            best = {'position': None, 'score': math.inf}   # Minimize
            
        for possible_move in state.available_moves():
            # Make move
            state.make_move(possible_move, player)
            # Recurse
            sim_score = self.minimax(state, other_player)
            # Undo move
            state.board[possible_move] = ' '
            state.current_winner = None
            sim_score['position'] = possible_move
            
            # Update best move
            if player == max_player:  # Maximizing player
                if sim_score['score'] > best['score']:
                    best = sim_score
            else:  # Minimizing player
                if sim_score['score'] < best['score']:
                    best = sim_score
                    
        return best


def play(game, x_player, o_player, print_game=True):
    """Main game loop"""
    if print_game:
        game.print_board_nums()
        
    letter = 'X'  # Starting letter
    
    while game.empty_squares():
        if letter == 'O':
            square = o_player.get_move(game)
        else:
            square = x_player.get_move(game)
            
        if game.make_move(square, letter):
            if print_game:
                print(f"\n{letter} makes a move to square {square}")
                game.print_board()
                print('')
                
            if game.current_winner:
                if print_game:
                    print(f"{letter} wins!")
                return letter
                
            letter = 'O' if letter == 'X' else 'X'  # Switch turns
            
        if print_game and not game.current_winner:
            print("It's a tie!")


def main():
    """Main function to start the game"""
    print("Welcome to Tic Tac Toe!")
    print("Here's the board with position numbers:")
    
    while True:
        print("\nChoose game mode:")
        print("1. Human vs AI")
        print("2. Human vs Human")
        print("3. AI vs AI")
        print("4. Quit")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            # Human vs AI
            human_letter = input("Choose your letter (X or O): ").upper()
            if human_letter not in ['X', 'O']:
                print("Invalid choice. Defaulting to X.")
                human_letter = 'X'
            
            ai_letter = 'O' if human_letter == 'X' else 'X'
            
            if human_letter == 'X':
                x_player = HumanPlayer('X')
                o_player = AIPlayer('O')
            else:
                x_player = AIPlayer('X')
                o_player = HumanPlayer('O')
                
        elif choice == '2':
            # Human vs Human
            x_player = HumanPlayer('X')
            o_player = HumanPlayer('O')
            
        elif choice == '3':
            # AI vs AI
            x_player = AIPlayer('X')
            o_player = AIPlayer('O')
            
        elif choice == '4':
            print("Thanks for playing!")
            break
            
        else:
            print("Invalid choice. Please try again.")
            continue
            
        # Start the game
        t = TicTacToe()
        play(t, x_player, o_player, print_game=True)
        
        play_again = input("\nDo you want to play again? (y/n): ").lower()
        if play_again != 'y':
            print("Thanks for playing!")
            break


if __name__ == '__main__':
    main()