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

if __name__ == "__main__":
    file_path = sys.argv[1]
    instructions = read_instructions(file_path)

    for key, value in instructions.items():
        print(f"{key} -> {value}")