
from itertools import product


buttons = [
    "[*7]",
    "[*8]",
    "[bksp]",
    "[0->1]",
    "[1->9]",
    "[oct]",
    "[8]",
    "[/2]",
    "[9]"
]


def execute(value, button):

    if button.startswith("[*"):
        return value * int(button[2:-1])

    if button.startswith("[/"):
        return value // int(button[2:-1])

    if "->" in button:
        a, b = button[1:-1].split("->")
        return int(str(value).replace(a, b))

    if button == "[oct]":
        return int(oct(value)[2:])

    if button == "[bksp]":
        return value // 10

    # Append
    a = int(button[1:-1])

    if value == 0:
        return a

    return int(str(value) + str(a))


results = {}

for sequence in product(buttons, repeat=3):

    value = 0

    for button in sequence:
        value = execute(value, button)

    results.setdefault(value, []).append(sequence)


# Skriv ut unika tal i stigande ordning

acksum = 0

print("Antal sekvenser:", len(buttons) ** 3)
print("Antal unika tal:", len(results))
print()

for value in sorted(results):
    acksum += value
    print(value)


# Spara även sekvenserna som genererade respektive tal
print("\nExempel på sekvenser:")
for value in sorted(results):
    print(value, ":", results[value][0])

print(acksum)
