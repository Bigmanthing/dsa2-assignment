import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import random

# Load the maze image
imageOfMaze = mpimg.imread("maze.png")

# Display the original image
plt.imshow(imageOfMaze)
plt.title("Original Maze")
# Check the image dimensions
#print("Image dimensions:", imageOfMaze.shape)



# Create an empty 21 x 21 maze
myMaze = np.zeros((21, 21), dtype=int)

# Convert the image into walls and paths
for row in range(21):
    for col in range(21):

        # Get the centre pixel of each square
        pixel = imageOfMaze[row * 10 + 5, col * 10 + 5]

        if pixel[0] > 0.5:
            myMaze[row][col] = 1  # Open path
        else:
            myMaze[row][col] = 0  # Wall

# Display the maze in the terminal
print("\n \n")
print("MAZE \n")

for row in myMaze:
    print(row)

plt.imshow(myMaze, cmap="gray")
plt.title("Original Maze")
plt.show()
# Find the entrance and exit
start = None
end = None

for col in range(21):

    # Check the top row for the entrance
    if myMaze[0][col] == 1:
        start = (0, col)

    # Check the bottom row for the exit
    if myMaze[20][col] == 1:
        end = (20, col)
print("\n")
print("Entrance:", start)
print("Exit:", end)

# Find valid movements from the robot's current position
def possible_moves(position):

    row, col = position

    directions = [
        (row - 1, col),  # Up
        (row + 1, col),  # Down
        (row, col - 1),  # Left
        (row, col + 1)   # Right
    ]

    moves = []

    for r, c in directions:

        # Check that the square is inside the maze
        if 0 <= r < 21 and 0 <= c < 21:

            # Check that the square is not a wall
            if myMaze[r][c] == 1:
                moves.append((r, c))

    return moves


print("Starting position:", start)
print("Possible moves:", possible_moves(start))
print("\n")

# Backtracking algorithm
def backtracking():

    stack = [start]
    visited = [start]

    while len(stack) > 0:

        current = stack[-1]

        # Check if the exit has been reached
        if current == end:
            return True, visited

        moves = possible_moves(current)
        found = False

        for move in moves:

            if move not in visited:
                stack.append(move)
                visited.append(move)
                found = True
                break

        # Go backwards if no new movement is possible
        if found == False:
            stack.pop()

    return False, visited


# Display the squares visited by the robot
def show_maze(visited):

    picture = myMaze.copy()

    for row, col in visited:
        picture[row][col] = 2

    plt.imshow(picture, cmap="viridis", vmin=0, vmax=2)
    plt.title("Visited Squares in yellow")
    plt.show()

##show_maze(visited)


# Las Vegas algorithm
def las_vegas():

    current = start
    visited = [start]
    steps = 0

    while steps < 200:

        # Check if the robot reached the exit
        if current == end:
            return True, visited

        # Find valid movements
        moves = possible_moves(current)

        # Stop if there are no possible movements
        if len(moves) == 0:
            break

        # Randomly select a movement
        current = random.choice(moves)

        # Record the movement
        visited.append(current)

        steps = steps + 1

    return current == end, visited
# Test Las Vegas 10,000 times
def test_las_vegas():

    successful_runs = 0

    for run in range(10000):

        success, visited = las_vegas()

        if success == True:
            successful_runs = successful_runs + 1

    success_rate = (successful_runs / 10000) * 100

    print("Total runs:", 10000)
    print("Successful runs:", successful_runs)
    print("Success rate:", success_rate, "%")




# Ask the user to choose an algorithm
print("1. Backtracking")
print("2. Las Vegas")

choice = input("Select one of the above algorithms: ")

print("\n")

if choice == "1":
    success, visited = backtracking()
    print("Backtracking success:", success)
    print("Squares visited:", len(visited))
    show_maze(visited)

elif choice == "2":
    success, visited = las_vegas()
    print("Las Vegas success:", success)
    print("Steps taken:", len(visited) - 1)
    print("Unique squares visited:", len(set(visited)))
    show_maze(visited)

else:
    print("Invalid choice")

