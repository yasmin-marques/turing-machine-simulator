import sys

from viewer import Viewer
from turing_machine import TuringMachine
from reader import read_instructions, read_initial_state
from tape import InfinityTape

if __name__ == "__main__":
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        tape_path = sys.argv[2]

    if not file_path or not tape_path:
        print("Usage: python main.py <instructions_file> <tape_file>")
        exit(1)

    instructions = read_instructions(file_path)
    turing_machine = TuringMachine(instructions, InfinityTape(tape_path), read_initial_state(file_path))
    viewer = Viewer(turing_machine)
    viewer.run()