import math

x = float(input("Enter the x coordinate : "))
y = float(input("Enter the y coordinate : "))

angle = int(input("Enter the angle for rotation : "))

theta = math.radians(angle)

new_x = x * math.cos(theta) - y * math.sin(theta)
new_y = x * math.sin(theta) + y * math.cos(theta)

print("original point", (x,y))

print("Point after rotation is ", (round(new_x),round(new_y)))