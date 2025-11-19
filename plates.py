def main():
    plate = input("Plate: ").strip()
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(plate):
    if not (2 <= len(plate) <= 6): return False

    if not plate[0].isalnum() and plate[1].isalnum(): return False

    number_started = False

    for char in plate[1:]:
        if not char.isalnum(): return False

        if char.isdigit():
            if not number_started:
                number_started = True

                if char == "0": return False

        elif number_started:
            return False

    return True


main()
