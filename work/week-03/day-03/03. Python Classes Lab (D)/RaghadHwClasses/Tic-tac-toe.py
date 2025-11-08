class Game:
    def __init__(self):
        self.turn = '❎'
        self.tie = False
        self.winner = None
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None,
        }
        self.winning_combos = [
            ('a1','b1','c1'), ('a2','b2','c2'), ('a3','b3','c3'),
            ('a1','a2','a3'), ('b1','b2','b3'), ('c1','c2','c3'),
            ('a1','b2','c3'), ('c1','b2','a3'),
        ]



    def print_board(self):
        b = self.board
        def cell(k): return b[k] if b[k] is not None else ' '
        print(f"""
              A   B   C
          1)  {cell('a1')} | {cell('b1')} | {cell('c1')}
              ----------
          2)  {cell('a2')} | {cell('b2')} | {cell('c2')}
              ----------
          3)  {cell('a3')} | {cell('b3')} | {cell('c3')}
        """.rstrip())

    def print_message(self):
        if self.tie:
            print("Tie game!")
        elif self.winner:
            print(f"{self.winner} wins the game!")
        else:
            print(f"It's player {self.turn}'s turn!")

    def render(self):
        self.print_board()
        self.print_message()

    def get_move(self):
        while True:
            move = input("Enter a valid move: ").strip().lower()
            if move not in self.board:
                print("Invalid")
                continue
            if self.board[move] is not None:
                print("already taken. Choose another.")
                continue
            return move

    def place_piece(self, move):
        self.board[move] = self.turn
    def check_for_winner(self):
        for a, b, c in self.winning_combos:
            v = self.board[a]
            if v and v == self.board[b] == self.board[c]:
                self.winner = v
                return True
        return False

    def check_for_tie(self):
        if self.winner:
            return False
        if all(v is not None for v in self.board.values()):
            self.tie = True
            return True
        return False


    def switch_turn(self):
        self.turn = '🅾️' if self.turn == '❎' else '❎'

    def play_game(self):
        print("Welcome to Tic-Tac-Toe!")
        while not self.winner and not self.tie:
            self.render()
            move = self.get_move()
            self.place_piece(move)
            if self.check_for_winner():
                break
            if self.check_for_tie():
                break
            self.switch_turn()
        self.render()


if __name__ == "__main__":
    Game().play_game()
