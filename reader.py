import sys 

def read_instructions(file_path):
    instructions = {}

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:

            line = line.strip()
            
            if not line:
                continue

            state, symbol, action, next_state = line.split()


            instructions[(state, symbol)] = (action, next_state)

    return instructions

def read_tape(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return list(file.read().strip())

def read_initial_state(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        line = file.readline().strip().split()[0]
        file.seek(0)

        return line