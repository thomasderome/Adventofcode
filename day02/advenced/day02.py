def load_map(path: str):
    with open(path, "r") as f:
        return f.read()

def main():
    pattern = "roygbv"
    index = 0
    index_copy = 0
    index_copy = index
    instruction = load_map("instruction.txt")
    counter = {i: instruction.count(i) for i in set(instruction)}
    best = ["", 0]

    for _ in range(len(instruction)):
        for letter, num in counter.items():
            if num <= 0: continue
            index_copy = index + 1
            while letter != pattern[index_copy % 6]: index_copy += 1
            if index_copy - index > best[1]:
                best[1] = index_copy - index
                best[0] = letter
        counter[best[0]] -= 1
        index += best[1]
        best = ["", 0]
    print(index)
main()
    