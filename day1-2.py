def main():
    dial = 50
    dial_count = 0

    with open("input.txt") as file:
        for line in file.readlines():
            moves: int = int(line.strip()[1:])
            if "L" in line.strip():
                if moves > 100:
                    moves = moves % 100
                dial = dial - moves
                if dial < 0:
                    dial = 100 + dial

            if "R" in line.strip():
                if moves > 100:
                    moves = moves % 100
                dial = dial + moves
                if dial < 0:
                    dial = 100 - dial
                if dial > 100:
                    dial = dial - 100

            if dial == 0 or dial == 100:
                dial_count += 1

    print(f"Dial value: {dial_count}")


if __name__ == "__main__":
    main()
