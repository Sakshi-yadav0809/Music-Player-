
import tkinter
from threading import *
import time
import math
import customtkinter as ctk
import pygame
from PIL import Image, ImageTk
import tkinter as tk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

pygame.mixer.init()


root = ctk.CTk()
root.title("Music Player")
root.geometry("500x700")
root.resizable(False, False)


songs = [
    "music/as.mp3",
    "music/cola.mp3",
    "music/rroll.mp3",
    "music/sset.mp3",
    "music/we.mp3"
]

covers = [
    "img/1.jpeg",
    "img/2.jpeg",
    "img/3.jpeg",
    "img/4.jpeg",
    "img/5.jpeg"
]

current_song = 0
song_length = 1

is_playing = False
is_paused = False



cover_label = tk.Label(
    root,
    bg="#121212",
    bd=0
)

cover_label.place(
    relx=0.5,
    rely=0.05,
    anchor="n"
)


song_label = ctk.CTkLabel(
    root,
    text="Mountain Music",
    font=("Arial", 30, "bold")
)

song_label.place(
    relx=0.5,
    rely=0.55,
    anchor="center"
)

artist_label = ctk.CTkLabel(
    root,
    text="Enjoy Your Journey",
    font=("Arial", 16),
    text_color="gray"
)

artist_label.place(
    relx=0.5,
    rely=0.60,
    anchor="center"
)


def load_cover(index):

    image = Image.open(covers[index])

    image = image.resize((320, 320))

    photo = ImageTk.PhotoImage(image)

    cover_label.configure(image=photo)

    cover_label.image = photo


def update_progress():

    if pygame.mixer.music.get_busy():

        current_time = pygame.mixer.music.get_pos() / 1000

        try:
            progressbar.set(
                current_time / song_length
            )
        except:
            pass

        root.after(200, update_progress)


def play_music():

    global song_length
    global is_playing
    global is_paused

    if is_playing:

        pygame.mixer.music.pause()

        play_btn.configure(text="▶")

        is_playing = False
        is_paused = True

        return

    if is_paused:

        pygame.mixer.music.unpause()

        play_btn.configure(text="⏸")

        is_playing = True
        is_paused = False

        return

    song = songs[current_song]

    pygame.mixer.music.load(song)

    pygame.mixer.music.play()

    sound = pygame.mixer.Sound(song)

    song_length = sound.get_length()

    load_cover(current_song)

    song_name = song.split("/")[-1]

    song_name = song_name.replace(".mp3", "")

    song_label.configure(
        text=song_name.replace("_", " ").title()
    )

    progressbar.set(0)

    update_progress()

    play_btn.configure(text="⏸")

    is_playing = True


def next_song():

    global current_song
    global is_playing
    global is_paused

    current_song += 1

    if current_song >= len(songs):
        current_song = 0

    is_playing = False
    is_paused = False

    play_music()


def previous_song():

    global current_song
    global is_playing
    global is_paused

    current_song -= 1

    if current_song < 0:
        current_song = len(songs) - 1

    is_playing = False
    is_paused = False

    play_music()


def volume(value):

    pygame.mixer.music.set_volume(float(value))


progressbar = ctk.CTkProgressBar(
    root,
    width=500,
    height=10,
    progress_color="#1DB954"
)

progressbar.place(
    relx=0.5,
    rely=0.70,
    anchor="center"
)

progressbar.set(0)


button_frame = ctk.CTkFrame(
    root,
    fg_color="transparent"
)

button_frame.place(
    relx=0.5,
    rely=0.80,
    anchor="center"
)


prev_btn = ctk.CTkButton(
    button_frame,
    text="⏮",
    width=70,
    height=70,
    corner_radius=35,
    fg_color="#282828",
    hover_color="#3a3a3a",
    command=previous_song
)

prev_btn.pack(
    side="left",
    padx=20
)


play_btn = ctk.CTkButton(
    button_frame,
    text="▶",
    width=100,
    height=100,
    corner_radius=50,
    fg_color="#1DB954",
    hover_color="#1ED760",
    text_color="white",
    font=("Arial", 38, "bold"),
    command=play_music
)

play_btn.pack(
    side="left",
    padx=20
)


next_btn = ctk.CTkButton(
    button_frame,
    text="⏭",
    width=70,
    height=70,
    corner_radius=35,
    fg_color="#282828",
    hover_color="#3a3a3a",
    command=next_song
)

next_btn.pack(
    side="left",
    padx=20
)


volume_label = ctk.CTkLabel(
    root,
    text="Volume",
    font=("Arial", 18)
)

volume_label.place(
    relx=0.5,
    rely=0.90,
    anchor="center"
)

volume_slider = ctk.CTkSlider(
    root,
    from_=0,
    to=1,
    width=350,
    command=volume
)

volume_slider.place(
    relx=0.5,
    rely=0.95,
    anchor="center"
)

volume_slider.set(0.5)

pygame.mixer.music.set_volume(0.5)


load_cover(0)

root.mainloop()