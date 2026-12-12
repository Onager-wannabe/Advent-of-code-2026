
from collections import deque


BUTTONS = [
    "[*7]", "[*8]", "[bksp]",
    "[0->1]", "[1->9]", "[oct]",
    "[8]", "[/2]", "[9]"
]

MAX_VALUE = 9999


def execute(value, button):

    if button == "[*7]":
        result = value * 7

    elif button == "[*8]":
        result = value * 8

    elif button == "[bksp]":
        result = value // 10

    elif button == "[0->1]":
        result = int(str(value).replace("0", "1"))

    elif button == "[1->9]":
        result = int(str(value).replace("1", "9"))

    elif button == "[oct]":
        result = int(oct(value)[2:])

    elif button == "[8]":
        result = 8 if value == 0 else int(str(value) + "8")

    elif button == "[/2]":
        result = value // 2

    elif button == "[9]":
        result = 9 if value == 0 else int(str(value) + "9")

    else:
        raise ValueError(f"Unknown button: {button}")

    # Overflow: operationen ignoreras
    if result > MAX_VALUE:
        return value

    return result


def find_reachable():

    visited = {0}
    queue = deque([0])

    while queue:

        value = queue.popleft()

        for button in BUTTONS:

            new_value = execute(value, button)

            if new_value not in visited:
                visited.add(new_value)
                queue.append(new_value)

    return visited


reachable = find_reachable()

print("Reachable numbers:", len(reachable))
print("Minimum:", min(reachable))
print("Maximum:", max(reachable))
print("Sum:", sum(reachable))
