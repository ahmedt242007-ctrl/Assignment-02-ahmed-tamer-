names = []

while True:
    try:
        names.append(input("Name: "))
    except EOFError:
        print()
        break

if len(names) == 1:
    names_text = names[0]
elif len(names) == 2:
    names_text = f"{names[0]} and {names[1]}"
elif len(names) > 2:
    names_text = ", ".join(names[:-1]) + f", and {names[-1]}"

if names:
    print(f"Adieu, adieu, to {names_text}")
