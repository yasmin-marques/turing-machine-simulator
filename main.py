import sys

from src.viewer import Viewer
from src.turing_machine import TuringMachine
from src.reader import read_instructions, read_initial_state, read_tape
from src.tape import InfinityTape

if __name__ == "__main__":
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        tape_path = sys.argv[2]
    else:
        print("Please provide a Turing machine instruction file and an input tape.")
        print("Example: py main.py instructions/palindrome.txt tapes/palindrome_tape01.txt")
        exit(1)

    instructions = read_instructions(file_path)
    tape = read_tape(tape_path)
    turing_machine = TuringMachine(instructions, InfinityTape(tape), read_initial_state(file_path))
    viewer = Viewer(turing_machine)
    viewer.run()