import cv2 as cv
import numpy as np

from functions import show_menu, get_int, crop_safe, clean_address, resolve_image_path


# -------------------------------
# Local helper for refresh display
# -------------------------------
def print_img():
    cv.destroyWindow("Image Editor")
    cv.imshow("Image Editor", image)
    cv.waitKey(1)


# -------------------------------
# Load the original image from user input
# -------------------------------

addr = clean_address(input("Enter image address: "))

# If no path is entered, fallback to the default sample image
if addr == "":
    addr = resolve_image_path("images/landscape.jpg")
else:
    addr = resolve_image_path(addr)

original = cv.imread(addr)    # Read image from disk

# Check whether image exists
if original is None:
    print("Image not found at the entered address!")
    exit()

# Create a copy of the original image.
# All editing operations will be performed on this copy.
image = original.copy()

# History Stack
history = []


# -------------------------------
# Main Program Loop
# Runs until the user chooses Exit
# -------------------------------
while True:

    # Continuously display the current image
    cv.imshow("Image Editor", image)

    # Small delay to allow the window to refresh
    cv.waitKey(1)

    # Show the available options
    show_menu()

    # Get user's menu choice
    choice = get_int("Enter your choice: ", 1, 18)


    # =====================================
    # 1. Convert image to grayscale
    # =====================================
    if choice == 1:

        # Save current image before editing
        history.append(image.copy())

        # Convert color image (BGR) to grayscale
        image = cv.cvtColor(image, cv.COLOR_BGR2GRAY)

        print("Image grayscaled successfully.")
        print_img()

        

    # =====================================
    # 2. Blur Image
    # =====================================
    elif choice == 2:

        history.append(image.copy())

        # Apply Gaussian Blur using a 9x9 kernel
        image = cv.GaussianBlur(image, (9, 9), 0)

        print("Image blurred successfully.")
        print_img()

        


    # =====================================
    # 3. Edge Detection
    # =====================================
    elif choice == 3:

        history.append(image.copy())

        # Canny works only on grayscale images.
        # Convert if the image is still colored.
        if len(image.shape) == 3:
            gray = cv.cvtColor(image, cv.COLOR_BGR2GRAY)
        else:
            gray = image

        # Detect edges
        image = cv.Canny(gray, 100, 200)

        print("Detected the edges successfully.")
        print_img()

        


    # =====================================
    # 4. Increase / Decrease Brightness
    # =====================================
    elif choice == 4:

        history.append(image.copy())
        # Ask user for brightness value
        brightness = get_int(
            "Brightness (-100 to 100): ",
            -100,
            100)

        # alpha controls contrast (kept 1)
        # beta controls brightness
        image = cv.convertScaleAbs(image, alpha=1, beta=brightness)

        print("Image brightness changed successfully.")
        print_img()

        


    # =====================================
    # 5. Resize Image
    # =====================================
    elif choice == 5:

        history.append(image.copy())
        # Get new dimensions
        width = get_int("Enter Width pixels: ", 1)
        height = get_int("Enter height pixels: ", 1)

        # Resize image
        image = cv.resize(image, (width, height))

        print("Image resized successfully.")
        print_img()

        


    # =====================================
    # 6. Rotate Image
    # =====================================
    elif choice == 6:

        history.append(image.copy())

        # Rotation angle entered by user
        angle = get_int("Enter Angle (-360 to 360): ", -360, 360)

        # Get image dimensions
        h, w = image.shape[:2]

        # Find center of image
        center = (w // 2, h // 2)

        # Create rotation matrix
        matrix = cv.getRotationMatrix2D(center, angle, 1)

        # Rotate image
        image = cv.warpAffine(image, matrix, (w, h))

        print("Image rotated successfully.")
        print_img()

        


    # =====================================
    # 7. Flip Image
    # =====================================
    elif choice == 7:

        history.append(image.copy())

        print("\nFlip Options")
        print("1. Horizontal")
        print("2. Vertical")

        flip_choice = get_int("Enter your choice: ", 1, 2)

        # Flip horizontally
        if flip_choice == 1:
            image = cv.flip(image, 1)
            print("Image flipped horizontally.")
            print_img()

        # Flip vertically
        elif flip_choice == 2:
            image = cv.flip(image, 0)
            print("Image flipped vertically.")
            print_img()


    # =====================================
    # 8. Crop Image
    # =====================================
    elif choice == 8:

        history.append(image.copy())

        # Get image size
        h, w = image.shape[:2]

        print(f"Image Size : Width = {w}, Height = {h}")

        # Ask user for crop rectangle
        x = get_int("Start X : ", 0)
        y = get_int("Start Y : ", 0)
        width = get_int("Crop Width (pixels): ", 1)
        height = get_int("Crop Height (pixels): ", 1)

        # Crop image using safe bound handling
        image = crop_safe(image, x, y, width, height)

        print("Image cropped successfully.")
        print_img()


    # =====================================
    # 9. Convert to Black & White
    # =====================================
    elif choice == 9:

        history.append(image.copy())

        # Convert to grayscale first if needed
        if len(image.shape) == 3:
            gray = cv.cvtColor(image, cv.COLOR_BGR2GRAY)
        else:
            gray = image

        # Ask threshold value
        threshold = get_int("Threshold (0-255): ", 0, 255)

        # Apply binary threshold
        _, image = cv.threshold(gray, threshold, 255, cv.THRESH_BINARY)

        print("Black & White Threshold applied.")
        print_img()

    # =====================================
    # 10. Undo Last Edit
    # =====================================
    elif choice == 10:

        # Check whether history contains any previous image
        if len(history) > 0:

            # Restore the last saved image
            image = history.pop()

            print("Undo successful.")

            cv.imshow("Image Editor", image)

        else:
            print("Nothing to undo.")

    # =====================================
    # 11. Save Image
    # =====================================
    elif choice == 11:

        import os

        # Create output folder if it doesn't exist
        os.makedirs("output", exist_ok=True)

        filename = input("Enter file name (without extension): ").strip()

        if filename == "":
            print("Invalid file name.")
        else:
            path = f"output/{filename}.jpg"

            cv.imwrite(path, image)

            print(f"Image saved successfully as {path}")


    # =====================================
    # 12. Reset Image
    # =====================================
    elif choice == 12:

        # Restore original image
        image = original.copy()

        # Remove all previous edits from history
        history.clear()

        cv.imshow("Image Editor", image)

        print("Image Reset Successfully.")


    # =====================================
    # 13. Contrast Adjustment
    # =====================================
    elif choice == 13:

        history.append(image.copy())

        contrast = get_int("Contrast (-100 to 100): ", -100, 100)
        image = cv.convertScaleAbs(image, alpha=1 + (contrast / 100.0), beta=0)

        print("Image contrast adjusted successfully.")
        print_img()


    # =====================================
    # 14. Sharpen Image
    # =====================================
    elif choice == 14:

        history.append(image.copy())

        kernel = np.array([
            [0, -1, 0],
            [-1, 5, -1],
            [0, -1, 0]
        ], dtype=np.float32)

        image = cv.filter2D(image, -1, kernel)

        print("Image sharpened successfully.")
        print_img()


    # =====================================
    # 15. Negative Image
    # =====================================
    elif choice == 15:

        history.append(image.copy())

        image = 255 - image

        print("Image converted to negative successfully.")
        print_img()


    # =====================================
    # 16. Histogram Equalization
    # =====================================
    elif choice == 16:

        history.append(image.copy())

        if len(image.shape) == 3:
            ycrcb = cv.cvtColor(image, cv.COLOR_BGR2YCrCb)
            ycrcb[:, :, 0] = cv.equalizeHist(ycrcb[:, :, 0])
            image = cv.cvtColor(ycrcb, cv.COLOR_YCrCb2BGR)
        else:
            image = cv.equalizeHist(image)

        print("Histogram equalization applied successfully.")
        print_img()


    # =====================================
    # 17. Change Image
    # =====================================
    elif choice == 17:

        new_addr = clean_address(input("Enter new image address: "))

        if new_addr == "":
            print("Image address cannot be empty.")
            continue

        new_addr = resolve_image_path(new_addr)
        new_image = cv.imread(new_addr)

        if new_image is None:
            print("Image not found at the entered address!")
        else:
            original = new_image.copy()
            image = original.copy()
            history.clear()

            print("Image changed successfully.")
            print_img()

    # =====================================
    # 18. Exit Program
    # =====================================
    elif choice == 18:

        print("Thank you for using Image Editor!")

        break


    # =====================================
    # Invalid Menu Choice
    # =====================================
    else:

        print("Invalid Choice")


# Close all OpenCV windows before exiting
cv.destroyAllWindows()

# Wait for a key press before program ends
cv.waitKey(0)