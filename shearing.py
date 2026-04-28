import matplotlib.pyplot as plt

# -----------------------------
# BOTH X AND Y SHEARING FUNCTION
# -----------------------------
def shear_both(points, a, b):
    """
    Formula:
    x' = x + a*y
    y' = y + b*x
    """

    new_points = []

    for x, y in points:
        x_new = x + a * y
        y_new = y + b * x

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

# Shearing factors
a = 0.5   # shear in x-direction
b = 0.3   # shear in y-direction

# Apply shearing in both directions
sheared_points = shear_both(points, a, b)


# -----------------------------
# DISPLAY POINTS
# -----------------------------
print("Original Points:")
print(points)

print("\nSheared Points in Both Directions:")
print(sheared_points)


# -----------------------------
# DRAWING THE SHAPES
# -----------------------------
x_original = [p[0] for p in points]
y_original = [p[1] for p in points]

x_sheared = [p[0] for p in sheared_points]
y_sheared = [p[1] for p in sheared_points]

plt.figure(figsize=(6, 6))

# Draw original square
plt.plot(x_original, y_original, marker='o', label='Original Square')

# Draw sheared square
plt.plot(x_sheared, y_sheared, marker='o', label='Sheared Square Both Directions')

plt.title("2D Shearing ( a=0.5 b=0.3 )")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")

plt.grid(True)

# This keeps the shape proportional
plt.axis("equal")

# Legend at right of title
plt.legend(loc='upper left', bbox_to_anchor=(1.02, 1.02))

plt.tight_layout()
plt.show()