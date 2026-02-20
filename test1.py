import sys
import math

# The while loop represents the game.
# Each iteration represents a turn of the game
# where you are given inputs (the heights of the mountains)
# and where you have to print an output (the index of the mountain to fire on)
# The inputs you are given are automatically updated according to your last actions.

# game loop
while True:
    mountain_height_list = []
    for i in range(8):
        print("pls enter number :")
        mountain_h = int(input())  # represents the height of one mountain.
        mountain_height_list.append(mountain_h)
        print("mountain height list now:")
        print(mountain_height_list)
        
    print("mountain height list before finding max:")
    print(mountain_height_list) 
    max_height = max(mountain_height_list)
    index_max_height = mountain_height_list.index(max_height)
    # Write an action using print
    # To debug: print("Debug messages...", file=sys.stderr, flush=True)

    # The index of the mountain to fire on.
    print("=================================")
    print(index_max_height)
    mountain_height_list[index_max_height] = 0

#9 8 7 3 6 5 2 4