import csv
import sys


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_path = sys.argv[1]
    output_path = sys.argv[2]

    try:
        with open(input_path) as before:
            students = []
            for row in csv.DictReader(before):
                last, first = row["name"].split(", ", 1)
                students.append({
                    "first": first,
                    "last": last,
                    "house": row["house"],
                })
    except OSError:
        sys.exit(f"Could not read {input_path}")

    with open(output_path, "w", newline="") as after:
        writer = csv.DictWriter(after, fieldnames=["first", "last", "house"])
        writer.writeheader()
        writer.writerows(students)


if __name__ == "__main__":
    main()
