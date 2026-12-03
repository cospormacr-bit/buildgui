
import tkinter as tk

window = tk.Tk()
window.title("Car Dealership Form")
window.geometry("420x720")
window.configure(bg="#eaf2f8")
window.resizable(False, False)

blue = "#234e70"
light_blue = "#d6eaf8"
white = "#ffffff"
dark = "#243447"

title = tk.Label(
    window,
    text="CAR DEALERSHIP",
    font=("Arial", 20, "bold"),
    bg="#eaf2f8",
    fg=blue
)
title.pack(pady=(18, 3))

subtitle = tk.Label(
    window,
    text="Vehicle registration form",
    font=("Arial", 10),
    bg="#eaf2f8",
    fg=dark
)
subtitle.pack(pady=(0, 12))

form = tk.Frame(window, bg=white, padx=22, pady=15)
form.pack(padx=22, fill="x")

tk.Label(form, text="Name", font=("Arial", 10, "bold"),
         bg=white, fg=dark).pack(anchor="w")
name_entry = tk.Entry(form, width=32, font=("Arial", 11),
                      relief="solid", bd=1)
name_entry.pack(fill="x", pady=(4, 10), ipady=4)

tk.Label(form, text="Age", font=("Arial", 10, "bold"),
         bg=white, fg=dark).pack(anchor="w")
age_entry = tk.Entry(form, width=32, font=("Arial", 11),
                     relief="solid", bd=1)
age_entry.pack(fill="x", pady=(4, 10), ipady=4)

tk.Label(form, text="Email", font=("Arial", 10, "bold"),
         bg=white, fg=dark).pack(anchor="w")
email_entry = tk.Entry(form, width=32, font=("Arial", 11),
                       relief="solid", bd=1)
email_entry.pack(fill="x", pady=(4, 10), ipady=4)

tk.Label(form, text="Choose a car", font=("Arial", 10, "bold"),
         bg=white, fg=dark).pack(anchor="w")

car = tk.StringVar(value="Mercedes")

tk.OptionMenu(
    form, car, "Mercedes", "Toyota", "Ford", "Honda",
    "BMW", "Volkswagen", "Nissan"
).pack(anchor="w", pady=(4, 10))

tk.Label(form, text="Engine type", font=("Arial", 10, "bold"),
         bg=white, fg=dark).pack(anchor="w")

engine_type = tk.StringVar(value="V2")
engine_frame = tk.Frame(form, bg=white)
engine_frame.pack(anchor="w", pady=(4, 8))

for engine in ["V2", "V3", "V4", "V5", "V6", "V8", "V10"]:
    tk.Radiobutton(
        engine_frame,
        text=engine,
        variable=engine_type,
        value=engine,
        bg=white,
        font=("Arial", 10)
    ).pack(side="left", padx=(0, 5))

result = tk.Label(
    window,
    text="",
    font=("Arial", 10, "bold"),
    bg="#eaf2f8",
    fg=blue,
    wraplength=350
)
result.pack(pady=10)

def register():
    name = name_entry.get().strip()
    age = age_entry.get().strip()
    email = email_entry.get().strip()

    if name == "" or age == "" or email == "":
        result.config(text="Please fill in all details!")
    else:
        result.config(
            text="Registration successful!\n"
            + name + " registered for " + car.get()
            + "\nEngine type: " + engine_type.get()
        )

def clear():
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    car.set("Mercedes")
    engine_type.set("V2")
    result.config(text="")

button_frame = tk.Frame(window, bg="#eaf2f8")
button_frame.pack(pady=2)

tk.Button(
    button_frame,
    text="Register",
    command=register,
    width=13,
    bg=blue,
    fg="white",
    font=("Arial", 10, "bold"),
    relief="flat"
).pack(side="left", padx=6, ipady=5)

tk.Button(
    button_frame,
    text="Clear",
    command=clear,
    width=13,
    bg="#d5dce3",
    fg=dark,
    font=("Arial", 10),
    relief="flat"
).pack(side="left", padx=6, ipady=5)

window.mainloop()
