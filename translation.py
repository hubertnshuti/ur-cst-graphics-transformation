import matplotlib.pyplot as plt

# -----------------------------
# TRANSLATION FUNCTION
# -----------------------------
def translate(points, tx, ty):
    """
    Formula from notes:
    x' = x + tx
    y' = y + ty
    """

    new_points = []

    for x, y in points:
        x_new = x + tx
        y_new = y + ty

        new_points.append((x_new, y_new))

    return new_points


# -----------------------------
# ORIGINAL SHAPE: SQUARE
# -----------------------------
# Square ABCD
points = [
    (0, 0),  # A
    (5, 0),  # B
    (5, 5),  # C
    (0, 5),  # D
    (0, 0)   # Back to A to close the square
]

# Translation values from notes exercise
tx = 2
ty = 3

# Apply translation
translated_points = translate(points, tx, ty)


# -----------------------------
# DISPLAY POINTS
# -----------------------------
print("Original Points:")
print(points)

print("\nTranslated Points:")
print(translated_points)


# -----------------------------
# DRAWING THE SHAPES
# -----------------------------
x_original = [p[0] for p in points]
y_original = [p[1] for p in points]

x_translated = [p[0] for p in translated_points]
y_translated = [p[1] for p in translated_points]

plt.figure(figsize=(6, 6))

# Draw original square
plt.plot(x_original, y_original, marker='o', label='Original Square')

# Draw translated square
plt.plot(x_translated, y_translated, marker='o', label='Translated Square')

plt.title("2D Translation (tx=2 ty=3)")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")

plt.grid(True)
plt.axis("equal")

plt.legend(loc='upper left', bbox_to_anchor=(1.02, 1.02))
plt.tight_layout()

plt.show()