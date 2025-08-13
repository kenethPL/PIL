from PIL import Image
from PIL import ImageFilter

with Image.open('Ado_2.jpeg') as pic_original:
    pic_original.show()

    pic_pray = pic_original.convert()
    pic_pray.save('Ado_2.jpeg')
    pic_pray.show()

    pic_up = pic_pray.transpose(Image.ROTATE_90)
    pic_up.save('Ado_2.jpeg')
    pic_up.show()