import pygame
from PIL import Image


def music1():
        from PIL import Image
        im = Image.open("happybirthday.jpg")
        im.show()


        pygame.init()
        pygame.mixer.music.load("happybirthday.mp3")
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
            break

def music2():
        from PIL import Image
        im = Image.open("merrychristmas.jpg")
        im.show()


        pygame.init()
        pygame.mixer.music.load("merrychristmas.mp3")
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
            break

def music3():
        from PIL import Image
        im = Image.open("halloween.png")
        im.show()


        pygame.init()
        pygame.mixer.music.load("halloween.mp3")
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
            break



import tkinter as tk

window = tk.Tk()
window.geometry("400x200")

button1 = tk.Button(window, text="happy birthday", command=music1)
button1.pack(side="left")
button2 = tk.Button(window, text="merry christmas", command=music2)
button2.pack(side="left")
button3 = tk.Button(window, text="halloween", command=music3)
button3.pack(side="left")

window.mainloop()