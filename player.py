import pygame
from PIL import Image

x = input("What song do u want? Happy birthday or eeee or eee ")

if x == "happy birthday":
    im = Image.open("cover1.jpg")
    im.show()
    pygame.init()
    pygame.mixer.music.load("nastelbom-happy-birthday-495860.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    y = input("Pause?")
    if y == "yes":
        pygame.mixer.music.pause()
        yy = input("Unpause?")
        if yy == "yes":
            pygame.mixer.music.unpause()

if x == "":
    im = Image.open(".jpg")
    im.show()
    pygame.init()
    pygame.mixer.music.load(".mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)