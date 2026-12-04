import tkinter as tk
from tkinter import font
from datetime import datetime

# -------------------------------
# CAR INFOTAINMENT WELCOME SCREEN
# -------------------------------

root = tk.Tk()
root.title("CAR SYSTEM")
root.configure(bg="#080D18")
root.attributes("-fullscreen", True)

# Colors
BG = "#080D18"
BLUE = "#00BFFF"
WHITE = "#FFFFFF"
GRAY = "#8995A8"
GREEN = "#00FF99"

boot_complete = False

# Fonts
clock_font = ("Arial", 48, "bold")
title_font = ("Arial", 36, "bold")
normal_font = ("Arial", 18)
small_font = ("Arial", 12)

# Main container
main = tk.Frame(root, bg=BG)
main.pack(expand=True, fill="both")

# Top status
status = tk.Label(
    main,
    text="● VEHICLE SYSTEM",
    font=small_font,
    fg=GREEN,
    bg=BG
)
status.pack(pady=(25, 5))

# Clock
clock = tk.Label(
    main,
    text="",
    font=clock_font,
    fg=BLUE,
    bg=BG
)
clock.pack(pady=10)

date_label = tk.Label(
    main,
    text="",
    font=normal_font,
    fg=GRAY,
    bg=BG
)
date_label.pack()

def update_clock():
    now = datetime.now()
    clock.config(text=now.strftime("%I:%M:%S %p"))
    date_label.config(text=now.strftime("%A, %B %d, %Y"))
    root.after(1000, update_clock)

update_clock()

# Welcome title
welcome = tk.Label(
    main,
    text="WELCOME ABOARD",
    font=title_font,
    fg=WHITE,
    bg=BG
)
welcome.pack(pady=(65, 10))

# Boot message
boot_label = tk.Label(
    main,
    text="",
    font=normal_font,
    fg=BLUE,
    bg=BG
)
boot_label.pack(pady=15)

boot_messages = [
    "Initializing vehicle systems...",
    "Connecting entertainment system...",
    "Loading navigation...",
    "Checking onboard systems...",
    "All systems ready."
]

def boot_sequence(index=0):
    if index < len(boot_messages):
        boot_label.config(text=boot_messages[index])
        root.after(1000, lambda: boot_sequence(index + 1))
    else:
        boot_label.config(
            text="SYSTEM READY",
            fg=GREEN
        )
        show_riders()

def show_riders():
    question = tk.Label(
        main,
        text="WHO'S RIDING TODAY?",
        font=("Arial", 25, "bold"),
        fg=WHITE,
        bg=BG
    )
    question.pack(pady=(45, 20))

    name_entry = tk.Entry(
        main,
        font=("Arial", 20),
        justify="center",
        bg="#152238",
        fg=WHITE,
        insertbackground=WHITE,
        relief="flat",
        width=25
    )
    name_entry.pack(pady=10)
    name_entry.insert(0, "Enter passenger names")

    def confirm():
        names = name_entry.get().strip()

        if names and names != "Enter passenger names":
            question.config(
                text=f"ENJOY THE RIDE, {names.upper()}!",
                fg=GREEN
            )
            name_entry.destroy()
            confirm_button.destroy()

    confirm_button = tk.Button(
        main,
        text="LET'S RIDE",
        font=("Arial", 16, "bold"),
        bg=BLUE,
        fg=BG,
        activebackground=GREEN,
        relief="flat",
        padx=35,
        pady=12,
        command=confirm
    )
    confirm_button.pack(pady=20)

# Bottom status
footer = tk.Label(
    main,
    text="CONNECTED  •  READY TO DRIVE",
    font=small_font,
    fg=GRAY,
    bg=BG
)
footer.pack(side="bottom", pady=25)

# Boot sequence
root.after(1000, boot_sequence)

# Press ESC to exit fullscreen
root.bind("<Escape>", lambda event: root.destroy())

root.mainloop()
