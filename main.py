import tkinter as tk
from email.mime import image, text
from idlelib import window
import tkinter as tk
from tkinter import Label

from PIL import Image, ImageTk

import requests

window = tk.Tk()
result = tk.Label(window,bg="skyblue",font=("Arial",25,"bold"))
result.pack(pady=20)
window.title("Hava Durumu")
window.geometry("800x800")
window.configure(bg="skyblue")
title = Label(text="HAVA DURUMU",font=("Arial","25","bold"))
title.pack(pady=20)





entry = tk.Entry(window)
entry.pack(pady=10)

API_KEY = "0ee65d1aaea3d9cfdb9f7ab4edff946e"





def get_weather():
    city= entry.get()
    url=f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=tr"
    response = requests.get(url)
    data = response.json()




    if response.status_code == 200:
         name = data["name"]
         description = data["weather"][0]["description"]
         temperature = data["main"]["temp"]
         result.config(text=f"{name}-{description}-{temperature}")
    else:
        result.config(text="Hata var")


tk.Button(window, text="Şehri Gir Ve Güncel Hava Durumunu Öğren", command=get_weather).pack()
window.mainloop()










