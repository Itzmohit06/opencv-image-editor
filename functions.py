from pathlib import Path

import cv2 as cv
import numpy as np

BASE_DIR = Path(__file__).resolve().parent


# --------------------------------------------------------
# Clean up a user-entered file path.
# This removes surrounding quotes if they exist.
# --------------------------------------------------------
def clean_address(address):
    address = address.strip()

    if len(address) >= 2 and address[0] == address[-1] and address[0] in ('"', "'"):
        address = address[1:-1].strip()

    return address


# --------------------------------------------------------
# Resolve a path relative to the project directory.
# --------------------------------------------------------
def resolve_image_path(address):
    address = clean_address(address)
    path = Path(address).expanduser()

    if not path.is_absolute():
        path = BASE_DIR / path

    return str(path.resolve())


# -------------------------------
# Display menu options
# -------------------------------
def show_menu():
    print("\n========== IMAGE EDITOR ==========")
    print("1. Convert to Grayscale")
    print("2. Blur Image")
    print("3. Edge Detection")
    print("4. Adjust Brightness")
    print("5. Resize Image")
    print("6. Rotate Image")
    print("7. Flip Image")
    print("8. Crop Image")
    print("9. Black & White Threshold")
    print("10. Undo Edit")
    print("11. Save Current Image")
    print("12. Reset to Original")
    print("13. Contrast Adjustment")
    print("14. Sharpen Image")
    print("15. Negative Image")
    print("16. Histogram Equalization")
    print("17. Change Image")
    print("18. Exit")
    print("\n========== ========== ==========")


# --------------------------------------------------------
# Function: get_int()
# Purpose : Safely take integer input from the user.
#
# Features:
# 1. Prevents the program from crashing if the user
#    enters letters or special characters.
# 2. Checks whether the entered value is within the
#    allowed range.
# 3. Keeps asking until the user enters a valid value.
# --------------------------------------------------------
def get_int(message, min_value=None, max_value=None):

    while True:

        try:
            # Read input from the user and convert it to integer
            value = int(input(message))

            # Check minimum allowed value
            if min_value is not None and value < min_value:
                print(f"Value must be at least {min_value}.")
                continue

            # Check maximum allowed value
            if max_value is not None and value > max_value:
                print(f"Value must be at most {max_value}.")
                continue

            # Valid input
            return value

        # Handle invalid input such as:
        # abc, @#$, 12.5, etc.
        except ValueError:
            print("Invalid input! Please enter a valid integer.")
        except EOFError:
            print("Input interrupted. Please try again.")
            continue


# --------------------------------------------------------
# Safely crop an image inside the valid image bounds.
# --------------------------------------------------------
def crop_safe(image, x, y, width, height):
    h, w = image.shape[:2]

    x = max(0, min(x, w))
    y = max(0, min(y, h))
    width = max(1, min(width, w - x))
    height = max(1, min(height, h - y))

    return image[y:y + height, x:x + width]

