from PIL import  Image
link_image="C:/Users/saran/Downloads/soleil.jpg"
image = Image.open(link_image)
image.show()

def affich_pixel(link_image,x,y):
    image = Image.open(link_image)
    value_pixel=image.getpixel((x,y))
    print(value_pixel)
    return value_pixel

affich_pixel(link_image,20,100)
    