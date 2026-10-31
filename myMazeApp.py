# program libraries
import numpy as np
import matplotlib.pyplot as matplt
import matplotlib.image as matimg
import random

# loads my maze image and sisplay onscreen
imageOfMyMaze = matimg.imread("maze.png")

matplt.imshow(imageOfMyMaze)
matplt.title("Starting Maze")

print("Image Dimensions:", imageOfMyMaze.shape)

# Convert maze image into ones and zeroes
myMaze = np.zeros((21, 21), dtype=int)

for row in range(21):
    for column in range(21):

        pixel = imageOfMyMaze[row * 10 + 5, column * 10 + 5]

        if pixel[0] > 0.5:
            myMaze[row][column] = 1
        else:
            myMaze[row][column] = 0


print("Maze")

for row in myMaze:
    print(row)

matplt.imshow(myMaze, cmap="gray")
matplt.title("21 X 21 Maze")
matplt.show()

# Locate the entrance and exit of the maze
starting = None
ending = None

for column in range(21):
    if myMaze[0][column] == 1:
        starting = (0, column)

    if myMaze[20][column] == 1:
        ending = (20, column)

print("Entrance:", starting)
print("Exit:", ending)


# Track movements
def possible_moves(position):
    
    row, column = position

    navigation = [
        (row - 1, column),
        (row + 1, column),
        (row, column - 1),
        (row, column + 1)]

    movements = []

    for r, c in navigation:
        if 0 <= r < 21 and 0 <= c < 21:
            if myMaze[r][c] == 1:
                movements.append((r, c))

    return movements

print("Starting location:", starting)
print("Possible movements:", possible_moves(starting))


def backtracking():

    startingStack = [starting]
    visitingStack = [starting]

    while len(startingStack) > 0:
        present = startingStack[-1]

        if present == ending:
            return True, visitingStack


        movements = possible_moves(present)
        found = False

        for move in movements:

            if move not in visitingStack:
                startingStack.append(move)
                visitingStack.append(move)
                found = True
                break

        if found == False:
            startingStack.pop()

    return False, visitingStack


def display_maze(visited):

    photo = myMaze.copy()

    for row, column in visited:
        photo[row][column] = 2

    matplt.imshow(photo, cmap="viridis", vmin=0, vmax=2)
    matplt.title("Backtracking - Visited Squares")
    matplt.show()

def las_vegas():

    present = starting
    visited = [starting]
    steps = 0

    while steps < 200:

        if present == ending:
            return True, visited

        movements = possible_moves(present)

        if len(movements) == 0:
            break

        present = random.choice(movements)

        visited.append(present)

        steps = steps + 1

    return present == ending, visited



# User interaction, get user to choose an algorithm
print("1. Backtracking")
print("2. Las Vegas")

userChoice = input("Please choose an algorithm: ")

if userChoice == "1":
    success, visited = backtracking()
    print("Backtracking success:", success)
    print("Squares visited:", len(visited))
    display_maze(visited)

elif userChoice == "2":
    success, visited = las_vegas()  
    print("Las Vegas success:", success)
    print("Steps taken:", len(visited) - 1)
    print("Unique squares visited: ", len(set(visited)))
    display_maze(visited)

else:
    print("invalid choice, please choose option 1 or 2")















































        
