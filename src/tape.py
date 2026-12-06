class InfinityTape:
    def __init__(self, tape):
        self.tape = tape
        self.length = len(self.tape)

    def write(self, symbol, position=0):
        if position < len(self.tape):
            self.tape[position] = symbol
        elif position == len(self.tape):
            self.tape.append(symbol)
        else:
            raise Exception("Invalid position")

    def remove(self, position):
        self.tape[position] = 'B'

    def get(self, position):
        return self.tape[position]
