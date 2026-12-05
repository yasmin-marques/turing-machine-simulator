from instructions import Instruction
import sys

def read_instructions(file_path):
    instructions = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            if not line:
                continue

            fields = line.split()

            if len(fields) != 4:
                raise ValueError(f"Invalid format at line {line_number}: {line}")

            state, symbol, action, next_state = fields

            if len(symbol) != 1 or len(action) != 1:
                raise ValueError(f"Invalid fomat at line {line_number}: {line}")

            instruction = Instruction(
                state, symbol, action, next_state
            )

            instructions.append(instruction)

    return instructions


if __name__ == "__main__":
    file_path = sys.argv[1] if len(sys.argv) > 1 else "instructions.txt"

    instructions = read_instructions(file_path)

    for instruction in instructions:
        print(instruction)
        print(instruction.get_type())
        print()