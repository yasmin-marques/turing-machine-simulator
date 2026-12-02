from reader import read_instructions

instructions = read_instructions("instructions.txt")

for instruction in instructions:
    print(instruction)
    print(instruction.get_type())
    print()