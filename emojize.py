import emoji


def main():
    text = input("Input: ")
    print("Output:", emoji.emojize(text, language="alias"))


main()
