class Instruction:
    def __init__(self, state, symbol, action, next_state):
        self.state = state
        self.symbol = symbol
        self.action = action
        self.next_state = next_state

    def get_type(self):
        if self.action == "R":
            return "move_right"
        if self.action == "L":
            return "move_left"
        return "write"

    def get_values(self):
        return self.state, self.symbol, self.action, self.next_state

    def __str__(self):
        return f"{self.state} {self.symbol} {self.action} {self.next_state}"