# opencv-image-editor

A simple Python image editor built with OpenCV that lets you load an image by entering its address, apply edits interactively, and save the modified result.

## Features

- Convert image to grayscale
- Blur the image
- Detect edges
- Adjust brightness
- Resize
- Rotate
- Flip horizontally or vertically
- Crop safely
- Convert to black and white using thresholding
- Undo the previous edit
- Save edited images to the `output/` folder
- Reset back to the original image
- Adjust contrast
- Sharpen
- Create a negative image
- Apply histogram equalization
- Change the current image at runtime by entering a new image address

## Project Files

- `image_editor.py` — main interactive editor application
- `functions.py` — shared helper utilities such as the menu, integer input validation, path cleaning, path resolution, and safe cropping
- `images/` — sample images used by the editor
- `output/` — saved edited images

## Requirements

Make sure you have Python installed, then install the required packages:

```bash
pip install opencv-python numpy
```

## Run the Project

From the project folder, run:

```bash
python image_editor.py
```

When the program starts, it will ask you to enter the image address:

```text
Enter image address:
```

You can enter either:

- a relative path such as `images/city.jpg`
- or a full absolute path such as `C:\path\to\image.jpg`

The program also accepts paths wrapped in quotes, such as `"C:\path\to\image.jpg"` or `'images/city.jpg'`. It automatically cleans the input before loading the image, so the user does not need to remove the quotes manually.

If you leave the prompt empty, the program will automatically load the default sample image from `images/landscape.jpg`.

The `images/` folder contains the built-in sample images that can be used directly, and the default fallback image is `images/landscape.jpg`.

## How to Use

1. Run the script.
2. Enter the image address when prompted.
3. Choose a transformation from the menu.
4. Follow the prompts to enter values.
5. Use option `11` to save the current image into the `output/` folder.
6. Use option `10` to undo the last change.
7. Use option `17` to load a different image during the session.

## Notes

- This project uses OpenCV window display, so a desktop environment is recommended.
- Saved images are written as `.jpg` files inside `output/`.
- If the entered image address is invalid, the program will show a not-found message and exit.
- The app handles simple quoted path input automatically, so the user does not need to remove the quotes manually.
