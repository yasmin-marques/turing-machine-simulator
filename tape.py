class InfinityTape:
    def __init__(self):
        self.tape = list("B111B11B")
        self.length = 8

    def write(self, symbol, position=0):
        print("position", position)
        print("symbol", symbol)
        print("tape", self.tape)
        print("len", len(self.tape))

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
