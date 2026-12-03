
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # Check length
    if len(s) < 2 or len(s) > 6:
        return False

    # Check first two characters are letters
    if not s[:2].isalpha():
        return False

    # Check all characters are letters or digits
    if not s.isalnum():
        return False

    # Check numbers are not in the middle
    number_started = False

    for char in s:
        if char.isdigit():
            if not number_started:
                number_started = True
                if char == "0":
                    return False
        elif number_started:
            return False

    return True


if __name__ == "__main__":
    main()
