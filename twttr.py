input_str = input("Input: ")

print("Output: ", end="")

for char in input_str:
    if char.lower() not in "aiueo":
        print(char, end="")

print()

# option
# print(''.join(c for c in input('Input: ') if c.lower() not in 'aeiou'))
