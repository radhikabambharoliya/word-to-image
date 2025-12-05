from num2words import num2words
from PIL import Image, ImageDraw, ImageFont

def number_to_image(number, filename="output.png"):
    # Convert number to words
    words = num2words(number).replace("-", " ").title()

    # Create white background image
    img = Image.new('RGB', (800, 300), color='white')
    draw = ImageDraw.Draw(img)

    # Load default font
    try:
        font = ImageFont.truetype("arial.ttf", 55)
    except:
        font = ImageFont.load_default()

    # Calculate text size using textbbox
    bbox = draw.textbbox((0, 0), words, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    # Center text
    position = ((800 - text_width) / 2, (300 - text_height) / 2)

    # Write text
    draw.text(position, words, fill="black", font=font)

    # Save image
    img.save(filename)
    print(f"Image saved as {filename}")


# MAIN
if __name__ == "__main__":
    number = int(input("Enter a number: "))
    number_to_image(number, "number_image.png")
