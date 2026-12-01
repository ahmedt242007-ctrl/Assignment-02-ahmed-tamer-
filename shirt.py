import os
import sys

from PIL import Image, ImageOps

ALLOWED_EXTENSIONS = (".jpg", ".jpeg", ".png")
SHIRT_PATH = "shirt.png"


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    before_path = sys.argv[1]
    after_path = sys.argv[2]

    before_ext = os.path.splitext(before_path)[1].lower()
    after_ext = os.path.splitext(after_path)[1].lower()

    if before_ext not in ALLOWED_EXTENSIONS:
        sys.exit("Invalid input")
    if after_ext not in ALLOWED_EXTENSIONS:
        sys.exit("Invalid output")
    if before_ext != after_ext:
        sys.exit("Input and output have different extensions")
    if not os.path.isfile(before_path):
        sys.exit("Input does not exist")

    shirt = Image.open(SHIRT_PATH)
    photo = Image.open(before_path)

    # Resize and crop the photo to the shirt's dimensions, using ImageOps.fit's defaults
    photo = ImageOps.fit(photo, shirt.size).convert("RGBA")

    # Use the shirt's transparency as the mask so only its opaque pixels are pasted
    photo.paste(shirt, (0, 0), shirt)

    # JPEG has no transparency, so convert back to RGB before saving
    if after_ext in (".jpg", ".jpeg"):
        photo = photo.convert("RGB")

    photo.save(after_path)


if __name__ == "__main__":
    main()
