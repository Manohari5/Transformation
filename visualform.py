import math
import matplotlib.pyplot as plt

# Input
x = float(input("Enter the x coordinate: "))
y = float(input("Enter the y coordinate: "))

angle = int(input("Enter the angle for rotation: "))

# Convert angle to radians
theta = math.radians(angle)

# Rotation
new_x = x * math.cos(theta) - y * math.sin(theta)
new_y = x * math.sin(theta) + y * math.cos(theta)


print("Original Point:", (x, y))
print("Point after rotation:", (round(new_x), round(new_y)))

# Plot original point in graphic
plt.scatter(x, y, color="blue", s=100, label="Original Point")
 
# Plot rotated point in graphic
plt.scatter(new_x, new_y, color="red", s=100, label="Rotated Point")

# Draw lines from origin
plt.plot([0, x], [0, y], 'b--')
plt.plot([0, new_x], [0, new_y], 'r--')

# Draw X and Y axes
plt.axhline(0, color='black')
plt.axvline(0, color='black')

# Labels
plt.title("2D Rotation Transformation")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.axis('equal')
plt.legend()

# Display graph
plt.show()