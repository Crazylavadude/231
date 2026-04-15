
from PIL import ImageGrab, Image



CHARS_IN_A_ROW = 90
MAX_CHAR_IN_MESSAGE = 2300


try:
  im = Image.open("output.png")
except:  
  print("ERROR: could not find output.png. Check it exists in the directory with your python files")
  exit()

block_size = 0
upper_pixel_row = 0
left_pixel_col = 0
detected = False
rgb_im = im.convert('RGB')
for i in range(0, rgb_im.height):
  for j in range(0, rgb_im.width): #getting the start point of the image and the block size
    r,g,b = rgb_im.getpixel((j,i))
    if r == 0 and g == 0 and b == 0: #checks the color of the pixel
      if not detected:
        upper_pixel_row = i
        left_pixel_col = j
      block_size += 1
      detected = True
    if detected and r > 0 and g > 0 and b > 0:
      break

msg_width = left_pixel_col + block_size * CHARS_IN_A_ROW
msg_height = rgb_im.height



this_is_stupid = False
r_list = []
g_list = []
b_list = []
for i in range(upper_pixel_row, msg_height, block_size):
    mid_i = i + int(block_size)
    if(this_is_stupid):
       break
    for j in range(left_pixel_col, msg_width, block_size):
        mid_j = j + int(block_size/2)
        if (mid_j < msg_width and mid_i < msg_height):
            r, g, b = rgb_im.getpixel((mid_j, mid_i))
            if (r == 255 and g == 255 and b == 255):
                this_is_stupid = True
                break
            r_list.append(r)
            g_list.append(g)
            b_list.append(b)


           


#print(r_list)
#print(g_list)
#print(b_list)
my_sentence = ""
for ints in range(len(r_list)):
   my_num = r_list[ints] + g_list[ints]*255 + b_list[ints]*65025
   my_num = (int)(my_num/5)
   #print(my_num)
   my_sentence = my_sentence + chr(my_num)
print(my_sentence)
  
