import time
from colors import Colors


def render_symbol(symbol, head, position=0):
    if position == head:
        return Colors.BLUE + symbol + Colors.RESET
    return symbol

class Viewer:
    def __init__(self, turing_machine, speed=500, color="blue"):
        self.turing_machine = turing_machine
        self.speed = speed
        self.color = color

    def run(self):
        while self.turing_machine.get_running_state():
            self.turing_machine.next_step()

            tape, head, instruction = self.turing_machine.now()
            state, head_value, action, next_state = instruction.get_values()

            print(tape)

            for i in range(tape.length):
                print(render_symbol(tape.get(i), head, i), end=" ")

            time.sleep(self.speed/1000)
