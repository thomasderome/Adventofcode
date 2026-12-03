def load_instruction(path: str) -> str:
    with open(path, 'r') as f:
        return f.read()

def robot_move():
    pattern = "roygbv"
    instruction = load_instruction("robot.txt")
    index = 0

    for i in instruction:
        index += 1
        while pattern[index % 6] != i: index += 1
    print(index)

robot_move()