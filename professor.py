import random


def main():
    level = get_level()
    score = 0

    for i in range(10):
        x = generate_integer(level)
        y = generate_integer(level)

        solved = False

        for j in range(3):
            try:
                answer = int(input(f"{x} + {y} = "))
            except ValueError:
                answer = -1

            if answer == x + y:
                score += 1
                solved = True
                break
            else:
                print("EEE")

        if solved == False:
            print(f"{x} + {y} = {x + y}")

    print("Score:", score)


def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level == 1 or level == 2 or level == 3:
                return level
        except ValueError:
            pass


def generate_integer(level):
    if level == 1:
        return random.randint(0, 9)
    elif level == 2:
        return random.randint(10, 99)
    elif level == 3:
        return random.randint(100, 999)
    else:
        raise ValueError


if __name__ == "__main__":
    main()
