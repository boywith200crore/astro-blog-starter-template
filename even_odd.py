"""Simple program to determine if a number is even or odd."""


def main() -> None:
    """Prompt the user for a number and report whether it is even or odd."""
    raw_input = input("Enter a number: ")
    number = int(raw_input)

    if number % 2 == 0:
        print(f"{number} is even.")
    else:
        print(f"{number} is odd.")


if __name__ == "__main__":
    main()
