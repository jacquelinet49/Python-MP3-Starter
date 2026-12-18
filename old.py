import pygame
from PIL import Image
import tkinter as tk

window = tk.Tk()
window.geometry("300x200")

val = 0
x = input("What song do u want? happy birthday or merry christmas or halloween")
if x == "happy birthday" or x == "Happy Birthday":
    im = Image.open("happybirthday.jpg")
    im.show()
    pygame.init()
    pygame.mixer.music.load("happybirthday.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

elif x == "merry christmas" or x == "Merry Christmas":
    im = Image.open("merrychristmas.jpg")
    im.show()
    pygame.init()
    pygame.mixer.music.load("merrychristmas.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    val = 1
elif x == "halloween" or x == "Halloween":
    im = Image.open("halloween.png")
    im.show()
    pygame.init()
    pygame.mixer.music.load("halloween.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)     
    val = 2

cover = ["happybirthday.jpg", "merrychristmas.jpg", "halloween.png"]
song = ["happybirthday.mp3", "merrychristmas.mp3", "halloween.mp3"]
y = input("Skip? yes or no")
if y == "yes" or y == "Yes":
    if val == 2:
        val = 0
        with Image.open(cover[val]) as imm:
                imm.show()
        pygame.init()
        pygame.mixer.music.load(song[val])
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)     
    else:
        with Image.open(cover[val+1]) as imm:
            imm.show()
        pygame.init()
        pygame.mixer.music.load(song[val+1])
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)     



