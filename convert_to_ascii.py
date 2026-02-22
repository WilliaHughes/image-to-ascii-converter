from PIL import Image

# Define ASCII characters to use (from light to dark)
ASCII_CHARS = ["@", "#", "S", "%", "?", "*", "+", ";", ":", ",", "."]

def scale_image(image, new_width=100):
    """
    Scales the image to maintain the aspect ratio.
    """
    width, height = image.size
    ratio = height / width
    new_height = int(new_width * ratio)
    return image.resize((new_width, new_height))

def grayscale_image(image):
    """
    Converts the image to grayscale.
    """
    return image.convert("L")

def map_pixels_to_ascii(image):
    """
    Converts each pixel to an ASCII character based on its intensity.
    """
    pixels = image.getdata()
    ascii_str = ""
    for pixel in pixels:
        ascii_str += ASCII_CHARS[pixel // 25]
    return ascii_str

def image_to_ascii(image_path, new_width=100):
    """
    Converts an image to ASCII art.
    """
    try:
        image = Image.open(image_path)
    except Exception as e:
        print(f"Error opening image: {e}")
        return

    image = scale_image(image, new_width)
    image = grayscale_image(image)
    ascii_str = map_pixels_to_ascii(image)

    # Split the ASCII string into lines based on the width
    ascii_str_len = len(ascii_str)
    ascii_img = "\n".join([ascii_str[index:index+new_width] for index in range(0, ascii_str_len, new_width)])

    return ascii_img

def save_ascii_art(ascii_art, output_file="ascii_art.txt"):
    """
    Saves the ASCII art to a text file.
    """
    with open(output_file, "w") as f:
        f.write(ascii_art)

def main():
    image_path = input("Enter the path to the image: ")
    new_width = int(input("Enter the width of the ASCII output: "))
    ascii_art = image_to_ascii(image_path, new_width)
    
    if ascii_art:
        print("\nASCII Art Generated:")
        print(ascii_art)
        save_choice = input("\nDo you want to save the ASCII art to a file? (y/n): ")
        if save_choice.lower() == "y":
            save_ascii_art(ascii_art)
            print("ASCII art saved to ascii_art.txt")
        else:
            print("ASCII art not saved.")
    else:
        print("No ASCII art generated.")

if __name__ == "__main__":
    main()
