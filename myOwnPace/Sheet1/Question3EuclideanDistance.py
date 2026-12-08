### Q4:- Write a program to find the Euclidean distance between two coordinates.
# Take both the coordinates from the user as input.

import math

x1, y1 = map(int, input("Enter first point (x1 y1): ").split())
x2, y2 = map(int, input("Enter second point (x2 y2): ").split())

euclidean_distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print(euclidean_distance)