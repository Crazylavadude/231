import tkinter as tk
import random
import turtle as trtl
from PIL import ImageGrab, Image


BLOCK_SIZE = 21 # default turtle size
TRTL_START_LOC = 500

message = str("The romantic period was around during the early 19th century and preached many ideals for paintings, poems, and literature works. The romantic period tended to preach ideals such as individualism and often included sublime features.”Romanticism emphasized the individual, the subjective, the irrational, the imaginative, the personal, the spontaneous, the emotional, the visionary, and the transcendental.” (Britannica). Thus the romantic period was often characterized as being idealistic and more emotional rather than pragmatic as a reaction to the previous enlightenment era. It also places a larger emphasis on the individual actions and how they can transcend past the natural world often through nature. Also “a new view of the artist as a supremely individual creator, whose creative spirit is more important than strict adherence to formal rules and traditional procedures;” (Britannica). This once again shows a clear picture of the romantic ideals being about rebelling against rules and that the individual must break these rules in order to ascend. Shelley’s book  Frankenstein connects in many ways to the romantic period and through these connections she also criticizes parts of the romantic ideals. Shelley manages this through Victor who in many ways embodies the ideals of the romantic period. These romantic ideals can be seen through Victor Frankenstein as he isolates himself and lets himself go wild to surpass the supernatural leading to the usurpation of the feminine role of birthing life as he creates it. This ability to usurp the power from women makes Victor believe that he can pass something great on to people like a god. “Victor Frankenstein is not only Promethean in his rebellious usurpation of the role of creator, but also sees himself as rightfully transcending boundaries to attain that Promethean ideal.” (Lobke 11). Victor’s desire to create something to transcend the boundaries of reality ultimately makes him believe he can be like Prometheus and pass down the fire to allow humanity to ascend to greater heights. In this way, Victor is related to the romantic period because he desires to rebel against the tyrannical nature of creating life to ultimately help humanity. Not to mention, in order to reach these heights Victor locked himself away from society showing another principle of the romantic ideal of isolationism. “In a solitary chamber, or rather cell, at the top of the house, and separated from all other apartments by a gallery and staircase, I kept my workshop of filthy creation” (Shelley 64). Victor in his attempt to rebel against the natural order isolates himself completely which aligns with the romantic ideals of isolation to transcend. However, the cracks of this transcendence are already showing as instead of it being a clean workshop that is proper, it is said to be a “filthy creation”. This already shows that despite his isolation his surpassing of the supernatural won’t bring any good to the world like Prometheus’s fire, instead it will be filthy. This isolation harming Victor is consistent in the story as “but I did not watch the blossom or the expanding leaves ---sights which before always yielded me supreme delight--so deeply was I engrossed in my occupation.” (Shelley 73). This isolation and dedication to his creation stops Victor from enjoying the sublimeness of nature. This illustrates one of Shelley’s critiques as the idealistic nature of the romantic period for isolation from the world forces them to miss out on the beauty of the natural world in their attempts to surpass it. Also Victor missing the view he usually enjoys illustrates how he becomes disconnected from the natural world from his attempt to transcend through isolation showing Shelley’s distrust in the ability to transcend natural boundaries when they can’t connect with nature due to their isolation. This isolation also harms Victor’s health,")
turned_into_ints = []
for characters in message:
    turned_into_ints.append(ord(characters))
r_list = []
g_list = []
b_list = []
for ints in turned_into_ints:
   ints = ints * 5
   r = ints%255
   g = int((ints%65025)/255)
   b = int(ints/65025)
   r_list.append(r)
   g_list.append(g)
   b_list.append(b)
print(r_list)
print(g_list)

screen = trtl.getscreen()
screen.setup(1.0, 1.0, startx=0, starty=0)


trtl.colormode(255)
trtl.hideturtle()
painter = trtl.Turtle()
painter.hideturtle()
painter.penup()
painter.speed(0)
painter.shape("square")
painter.goto(-TRTL_START_LOC -440, TRTL_START_LOC)
painter.color((0,0,0))
painter.stamp()


index = 0
while index < len(turned_into_ints):
  painter.forward(BLOCK_SIZE)
  if index % 90 == 0:
    painter.goto(-TRTL_START_LOC -440, painter.ycor()-BLOCK_SIZE)#moves it to next line
  painter.color(r_list[index],g_list[index],b_list[index])
  painter.stamp()
  index += 1
painter.forward(BLOCK_SIZE)
if index % 90 == 0:
    painter.goto(-TRTL_START_LOC - 440, painter.ycor()-BLOCK_SIZE)#moves it to next line
painter.color(255,255,255)
painter.stamp()


def create_image(): #basically finds the canvas and it's root to try to make an image of the whole window
  root = trtl.getcanvas().winfo_toplevel()
  x0 = root.winfo_rootx()
  y0 = root.winfo_rooty()
  x1 = x0 + root.winfo_width()
  y1 = y0 + root.winfo_height()
  painter.hideturtle()
  ImageGrab.grab().crop((x0, y0, x1, y1)).save("output.png")


try: #to prevent the program from crashing if it fails
  create_image()
  tk.messagebox.showinfo(message="Your screenshot was captured in the output.png file.")
except:
  tk.messagebox.showinfo(message="Take a manual sreenshot of the encoding.\nSave/rename the file to \"output\".\nClose the window when done.")
  trtl.mainloop()


answer = tk.messagebox.askyesno(message="Is your output file correct?")
if not answer:
  tk.messagebox.showinfo(message="Take a manual sreenshot of the encoding.\nSave/rename the file to \"output.png\".\nClose the window when done.")
  trtl.mainloop()
