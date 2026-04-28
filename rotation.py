import math
import matplotlib.pyplot as plt

# -----------------------------
# ROTATION FUNCTION
# -----------------------------
def rotate(points, angle_degrees):
    """
    Formula from notes:
    x' = x*cos(theta) - y*sin(theta)
    y' = x*sin(theta) + y*cos(theta)

    Positive angle = counterclockwise
    Negative angle = clockwise
    """

    theta = math.radians(angle_degrees)

    new_points = []

    for x, y in points:
        x_new = x * math.cos(theta) - y * math.sin(theta)
        y_new = x * math.sin(theta) + y * math.cos(theta)

        new_points.append((x_new, y_new))

    return new_points


# -----------------------------
# ORIGINAL SHAPE: SQUARE
# -----------------------------
points = [
    (0, 0),  # A
    (5, 0),  # B
    (5, 5),  # C
    (0, 5),  # D
    (0, 0)   # Back to A to close the square
]

# Rotation angle
angle = 45   # 45 degrees counterclockwise

# Apply rotation
rotated_points = rotate(points, angle)


# -----------------------------
# DISPLAY POINTS
# -----------------------------
print("Original Points:")
print(points)

print("\nRotated Points:")
for p in rotated_points:
    print(p)


# -----------------------------
# DRAWING THE SHAPES
# -----------------------------
x_original = [p[0] for p in points]
y_original = [p[1] for p in points]

x_rotated = [p[0] for p in rotated_points]
y_rotated = [p[1] for p in rotated_points]

plt.figure(figsize=(6, 6))

# Draw original square
plt.plot(x_original, y_original, marker='o', label='Original Square')

# Draw rotated square
plt.plot(x_rotated, y_rotated, marker='o', label='Rotated Square')

plt.title("2D Rotation ( angle = 45 degrees )")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")

plt.grid(True)
plt.axis("equal")

# Legend at the right side near the title
plt.legend(loc='upper left', bbox_to_anchor=(1.02, 1.02))

plt.tight_layout()
plt.show()