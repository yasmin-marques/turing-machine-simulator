from viewer import Viewer
from turing_machine import TuringMachine
from reader import read_instructions, read_initial_state
from tape import InfinityTape

if __name__ == "__main__":
    instructions = read_instructions("instructions.txt")
    turing_machine = TuringMachine(instructions, InfinityTape(), read_initial_state("instructions.txt"))
    viewer = Viewer(turing_machine)
    viewer.run()