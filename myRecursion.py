# DSA2 - RECURSION

import random

def follow_instructions(instructions: list[str]) -> list[int]:

    visited = []

    # Recursive function
    def following(index):

        # test index
        if index >= len(instructions):
            return

        visited.append(index)

        color = instructions[index]

        if color == "green":
            next_index = index + 1

        elif color == "red":
            next_index = 2 * index +1

        elif color == "blue":
            next_index = len(instructions)

            for i in range(index + 1, len(instructions)):
                if instructions[i] == "blue":
                    next_index = i + 1
                    break

        # recursion call
        return following(next_index)

    following(0)

    return visited

# Test recursion function
yourColors = ["blue","green","red","blue","green","red"]

print("Colors: ", yourColors)
print("Visited Indexes:", follow_instructions(yourColors))


# Generate two random color lists to testing

myColors = ["blue","red","green"]

colorGen1 = []
colorGen2 = []

for i in range(8):
    colorGen1.append(random.choice(myColors))
    colorGen2.append(random.choice(myColors))


# colorGen1 output
print("\n")
print("My First Colors:", colorGen1)
print("Visited Indexes:", follow_instructions(colorGen1))


# colorGen2 output
print("\n")
print("My Second Colors:", colorGen2)
print("Visited Indexes:", follow_instructions(colorGen2))



























