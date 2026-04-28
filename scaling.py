import matplotlib.pyplot as plt

# -----------------------------
# SCALING FUNCTION
# -----------------------------
def scale(points, sx, sy):
    """
    Formula from notes:
    x' = x * sx
    y' = y * sy
    """

    new_points = []

    for x, y in points:
        x_new = x * sx
        y_new = y * sy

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

# Scaling values
sx = 2
sy = 2

# Apply scaling
scaled_points = scale(points, sx, sy)


# -----------------------------
# DISPLAY POINTS
# -----------------------------
print("Original Points:")
print(points)

print("\nScaled Points:")
print(scaled_points)


# -----------------------------
# DRAWING THE SHAPES
# -----------------------------
x_original = [p[0] for p in points]
y_original = [p[1] for p in points]

x_scaled = [p[0] for p in scaled_points]
y_scaled = [p[1] for p in scaled_points]

plt.figure(figsize=(6, 6))

# Draw original square
plt.plot(x_original, y_original, marker='o', label='Original Square')

# Draw scaled square
plt.plot(x_scaled, y_scaled, marker='o', label='Scaled Square')

plt.title("2D Scaling (sx=2 sy=2)")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")

plt.grid(True)
plt.axis("equal")

# Legend on the right side near the title
plt.legend(loc='upper left', bbox_to_anchor=(1.02, 1.02))

plt.tight_layout()
plt.show()