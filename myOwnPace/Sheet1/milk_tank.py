### Q10:- Given the height, width and breadth of a milk tank,
# you have to find out how many glasses of milk can be obtained? Assume all the inputs are provided by the user.
'''
Input:
Dimensions of the milk tank
H = 20cm, L = 20cm, B = 20cm

Dimensions of the glass
h = 3cm, r = 1cm
'''
import math

H = float(input("Tank height: "))
L = float(input("Tank length: "))
B = float(input("Tank breadth: "))

h = float(input("Glass height: "))
r = float(input("Glass radius: "))

tank_volume = H * L * B
glass_volume = math.pi * r * r * h

glasses = tank_volume / glass_volume
print("Number of glasses =", int(glasses))  # 848.8263631567752 use int(glasses to remove decimal)