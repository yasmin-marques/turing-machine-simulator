from .movement import MovementEnum
from .instructions import Instruction

class TuringMachine:
    def __init__(self, instructions, tape, initial_state):
        self.instructions = instructions # map
        self.tape = tape
        self.head = 0 # array pos
        self.state = initial_state
        self.is_running = True

    def read_head(self):
        return self.tape.get(self.head)

    def get_running_state(self):
        return self.is_running

    def next_step(self):
        if not self.is_running:
            return

        instruction = self.instructions.get((self.state, self.read_head()))

        if instruction is None:
            self.is_running = False
            return

        action, next_state = instruction

        if action in MovementEnum:
            action = MovementEnum(action)
            self.head += 1 if action == MovementEnum.RIGHT else -1
        else:
            self.tape.write(action, self.head)

        self.state = next_state

    def now(self):
        head_value = self.read_head()
        instruction = self.instructions.get((self.state, head_value))

        if instruction is None:
            return self.tape, self.head, None

        action, next_state = instruction

        return self.tape, self.head, Instruction(self.state, head_value, action, next_state)