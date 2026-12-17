import pygame
from PIL import Image

x = input("What song do u want? happy birthday or merry christmas or halloween")
song = []
if x == "happy birthday" or x == "Happy Birthday":
    im = Image.open("happybirthday.jpg")
    im.show()
    pygame.init()
    pygame.mixer.music.load("happybirthday.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    song.append(x)
    print(song)

elif x == "merry christmas" or x == "Merry Christmas":
    im = Image.open("santa.jpg")
    im.show()
    pygame.init()
    pygame.mixer.music.load("merrychristmas.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
elif x == "halloween" or x == "Halloween":
    im = Image.open("halloween.png")
    im.show()
    pygame.init()
    pygame.mixer.music.load("halloween.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)     

# song = ["happybirthday", "merrychristmas", "halloween"]
# y = input("Skip? yes or no")
# if y == "yes":
#     im = Image.open(song[1])



