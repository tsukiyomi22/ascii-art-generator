import os
from PIL import Image
import numpy as np

def text_to_ascii(text: str, width: int = 80) -> str:
    """
    Convert text to ASCII art.

    Args:
        text (str): The input text.
        width (int): The width of the output ASCII art. Defaults to 80.

    Returns:
        str: The ASCII art representation of the input text.
    """

    # Define a dictionary mapping characters to ASCII art
    ascii_art = '@%#*+=-:. '

    # Calculate the number of rows needed for the ASCII art
    num_rows = (len(text) + width - 1) // width

    # Initialize an empty string to store the ASCII art
    ascii_text = ''

    # Iterate over each row in the ASCII art
    for i in range(num_rows):
        # Extract a chunk of text from the input text based on the current row number
        chunk = text[i * width:(i + 1) * width]

        # Calculate the ASCII art representation of the chunk
        ascii_row = ''.join(ascii_art[(ord(c) - ord('!')) % len(ascii_art)] for c in chunk)

        # Add padding to the ASCII row if necessary
        ascii_row += ' ' * (width - len(ascii_row))

        # Add the ASCII row to the overall ASCII art
        ascii_text += ascii_row + '\n'

    return ascii_text.strip()


def image_to_ascii(image_path: str, width: int = 80) -> str:
    """
    Convert an image to ASCII art.

    Args:
        image_path (str): The path to the input image.
        width (int): The width of the output ASCII art. Defaults to 80.

    Returns:
        str: The ASCII art representation of the input image.
    """

    # Open the image using PIL
    try:
        img = Image.open(image_path)
    except FileNotFoundError:
        return "Error: Image file not found."
    except Exception as e:
        return f"Error: {str(e)}"

    # Convert the image to grayscale
    img = img.convert('L')

    # Resize the image to fit within the specified width
    img = img.resize((width, int(img.height * (width / img.width))))

    # Calculate the number of rows needed for the ASCII art
    num_rows = img.height

    # Initialize an empty string to store the ASCII art
    ascii_text = ''

    # Iterate over each pixel in the image
    for i in range(num_rows):
        # Extract a chunk of pixels from the image based on the current row number
        chunk = [img.getpixel((j, i)) for j in range(img.width)]

        # Calculate the ASCII art representation of the chunk
        ascii_row = ''.join(ascii_art[(255 - pixel) % len(ascii_art)] for pixel in chunk)

        # Add padding to the ASCII row if necessary
        ascii_row += ' ' * (width - len(ascii_row))

        # Add the ASCII row to the overall ASCII art
        ascii_text += ascii_row + '\n'

    return ascii_text.strip()


def main():
    """
    Main function for the ASCII art generator.
    """

    # Example usage:
    if __name__ == "__main__":
        print(text_to_ascii("Hello, World!"))
        print(image_to_ascii('path/to/image.jpg'))

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {str(e)}")