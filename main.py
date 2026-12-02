from instructions import Instruction

#ex. slides
instructions = [
    Instruction("q1", "B", "R", "q2"),
    Instruction("q2", "1", "R", "q2"),
    Instruction("q2", "B", "1", "q3"),
    Instruction("q3", "1", "R", "q3"),
    Instruction("q3", "B", "1", "q1")
]

for instruction in instructions:
    print(instruction)
    print(instruction.get_type())
    print()