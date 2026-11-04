# DSA2 - RECURSION
import random

def follow_instructions(instructions: list[str]) -> list[int]:

    visited = []

    # Recursive function
    def following(myStr):

        # test index
        if index >= len(instructions):
            return

        visited.append(index)

        colour = instructions[index]

        if colour == "green":
            next_index = index + 1

        elif colour == "red":
            next_index

        elif color == "blue":
            next_index = len(instruction)

            for i in range(index + 1, len(instructions)):
                if instructions[i] == "blue":
                    next_index = i + 1
                    break

        # recursion call
        return following(next_index)

    following(0)

    return visited
