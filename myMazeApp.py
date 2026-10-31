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
























        
