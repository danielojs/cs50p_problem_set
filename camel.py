def main():
    # prompt user for the input
    camel = input("camelCase: ")
    snake_case(camel)


def snake_case(camel):

    if not camel:
        return ""

    words = []
    current = camel[0]

    for char in camel[1:]:
        if char.isupper():
            # uppercase → start a new word
            words.append(current.lower())
            current = char
        else:
            current += char

    # append the last piece
    words.append(current.lower())
    results = "_".join(words)

    print("snake_case:", results)


main()
