from PIL import Image, ImageDraw


def make_image(color):
    img = Image.new("RGB", (200, 100), color)
    ImageDraw.Draw(img).rectangle([20, 20, 180, 80], outline="white", width=3)
    return img.size, img.getpixel((0, 0))
