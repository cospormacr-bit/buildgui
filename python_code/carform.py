
import tkinter as tk
from tkinter import ttk
import re

# ---------------- WINDOW SETTINGS ----------------

window = tk.Tk()
window.title("Car Dealership Form")
window.geometry("480x850")
window.configure(bg="#0B1220")
window.resizable(False, False)

# ---------------- COLOURS & FONTS ----------------

BG = "#0B1220"
CARD = "#111D32"
INPUT_BG = "#192944"
BLUE = "#3B82F6"
CYAN = "#06B6D4"
WHITE = "#F1F5F9"
GREY = "#94A3B8"
GREEN = "#34D399"
RED = "#FB7185"

FONT = "Segoe UI"

# ---------------- STYLES ----------------

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Car.TCombobox",
    fieldbackground=INPUT_BG,
    background=INPUT_BG,
    foreground=WHITE,
    arrowcolor=CYAN,
    bordercolor=BLUE,
    lightcolor=BLUE,
    darkcolor=BLUE,
    padding=8,
    font=(FONT, 11)
)

style.map(
    "Car.TCombobox",
    fieldbackground=[("readonly", INPUT_BG)],
    foreground=[("readonly", WHITE)],
    selectbackground=[("readonly", BLUE)],
    selectforeground=[("readonly", WHITE)]
)

# ---------------- MAIN CONTAINER ----------------

main = tk.Frame(window, bg=BG, padx=30, pady=20)
main.pack(fill="both", expand=True)

# ---------------- TITLE ----------------

title = tk.Label(
    main,
    text="🚗 Car Dealership",
    font=(FONT, 24, "bold"),
    bg=BG,
    fg=CYAN
)
title.pack(pady=(5, 0))

subtitle = tk.Label(
    main,
    text="DRIVE YOUR DREAMS",
    font=(FONT, 10, "bold"),
    bg=BG,
    fg=GREY
)
subtitle.pack(pady=(3, 22))

# ---------------- HELPER FUNCTIONS ----------------

def create_label(text):
    tk.Label(
        main,
        text=text,
        font=(FONT, 11, "bold"),
        bg=BG,
        fg=WHITE,
        anchor="w"
    ).pack(fill="x", pady=(8, 4))


def create_entry(placeholder):
    entry = tk.Entry(
        main,
        font=(FONT, 11),
        bg=INPUT_BG,
        fg=WHITE,
        insertbackground=CYAN,
        relief="flat",
        highlightthickness=1,
        highlightbackground="#334766",
        highlightcolor=BLUE
    )
    entry.pack(fill="x", ipady=8, pady=(0, 5))

    # Placeholder text
    entry.insert(0, placeholder)
    entry.config(fg=GREY)

    def on_focus_in(event):
        if entry.get() == placeholder:
            entry.delete(0, tk.END)
            entry.config(fg=WHITE)

    def on_focus_out(event):
        if not entry.get():
            entry.insert(0, placeholder)
            entry.config(fg=GREY)

    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)

    return entry


def get_entry_value(entry, placeholder):
    value = entry.get().strip()
    if value == placeholder:
        return ""
    return value


# ---------------- NAME ----------------

create_label("👤  Name")
name_entry = create_entry("Enter your name")

# ---------------- AGE ----------------

create_label("🎂  Age")
age_entry = create_entry("Enter your age")

# ---------------- EMAIL ----------------

create_label("✉  Email")
email_entry = create_entry("Enter your email")

# ---------------- CHOOSE A CAR ----------------

create_label("🚘  Choose A Car")

car = tk.StringVar(value="Mercedes")

cars = [
    "Mercedes",
    "Toyota",
    "Ford",
    "Honda",
    "BMW",
    "Volkswagen",
    "Nissan"
]

car_menu = ttk.Combobox(
    main,
    textvariable=car,
    values=cars,
    state="readonly",
    style="Car.TCombobox",
    font=(FONT, 11)
)
car_menu.pack(fill="x", ipady=3, pady=(0, 8))

# ---------------- ENGINE TYPE ----------------

create_label("⚙  Engine Type")

engine_type = tk.StringVar(value="V2")

engine_frame = tk.Frame(main, bg=BG)
engine_frame.pack(fill="x", pady=(2, 10))

engines = ["V2", "V3", "V4", "V5", "V6", "V8", "V10"]

for i, engine in enumerate(engines):
    radio = tk.Radiobutton(
        engine_frame,
        text=engine,
        variable=engine_type,
        value=engine,
        font=(FONT, 10),
        bg=BG,
        fg=WHITE,
        activebackground=BG,
        activeforeground=CYAN,
        selectcolor=INPUT_BG,
        cursor="hand2"
    )
    radio.grid(row=i // 4, column=i % 4, padx=(0, 12),
               pady=4, sticky="w")

# ---------------- RESULT MESSAGE ----------------

result = tk.Label(
    main,
    text="",
    font=(FONT, 10, "bold"),
    bg=BG,
    fg=GREEN,
    wraplength=400,
    justify="left",
    anchor="w"
)
result.pack(fill="x", pady=(5, 8))


# ---------------- REGISTER FUNCTION ----------------

def register():
    name = get_entry_value(name_entry, "Enter your name")
    age = get_entry_value(age_entry, "Enter your age")
    email = get_entry_value(email_entry, "Enter your email")

    if not name or not age or not email:
        result.config(
            text="Please fill in all details!",
            fg=RED
        )
        return

    if not age.isdigit() or int(age) < 18 or int(age) > 120:
        result.config(
            text="Please enter a valid age (18–120).",
            fg=RED
        )
        return

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        result.config(
            text="Please enter a valid email address.",
            fg=RED
        )
        return

    result.config(
        text=(
            f"✓ Registration Successful!\n\n"
            f"Name: {name}\n"
            f"Age: {age}\n"
            f"Email: {email}\n"
            f"Car: {car.get()}\n"
            f"Engine: {engine_type.get()}"
        ),
        fg=GREEN
    )


# ---------------- CLEAR FUNCTION ----------------

def clear():
    for entry, placeholder in [
        (name_entry, "Enter your name"),
        (age_entry, "Enter your age"),
        (email_entry, "Enter your email")
    ]:
        entry.delete(0, tk.END)
        entry.insert(0, placeholder)
        entry.config(fg=GREY)

    car.set("Mercedes")
    engine_type.set("V2")
    result.config(text="")

button_frame = tk.Frame(main, bg=BG)
button_frame.pack(fill="x", pady=(5, 10))

register_button = tk.Button(
    button_frame,
    text="✓  Register",
    command=register,
    font=(FONT, 11, "bold"),
    bg=BLUE,
    fg=WHITE,
    activebackground=CYAN,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    pady=10
)
register_button.pack(side="left", fill="x", expand=True, padx=(0, 6))

clear_button = tk.Button(
    button_frame,
    text="↻  Clear",
    command=clear,
    font=(FONT, 11, "bold"),
    bg="#334155",
    fg=WHITE,
    activebackground="#475569",
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    pady=10
)
clear_button.pack(side="left", fill="x", expand=True, padx=(6, 0))


window.mainloop()
