class InfinityTape:
    def __init__(self):
        self.tape = ['B']

    def write(self, symbol, position=0):
        if len(self.tape) <= position:
            self.tape[position] = symbol

        if position == len(self.tape):
            self.tape.append(symbol)

        raise Exception("Invalid position")

    def remove(self, position):
        self.tape[position] = 'B'
