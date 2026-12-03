import tkinter as tk

window = tk.Tk()
window.title("Car Dealership Form")
window.geometry("400x700")
window.configure(bg="lightblue")

title = tk.Label(window, text=" Car Dealership 🚗",
                 font=("Montserrat", 22, "bold"))
title.pack(pady=20)

tk.Label(window, text="Name", font=("Montserrat", 12, "bold")).pack()
name_entry = tk.Entry(window, width=30)
name_entry.pack(pady=5)

tk.Label(window, text="Age", font=("Montserrat",12, "bold")).pack()
age_entry = tk.Entry(window, width=30)
age_entry.pack(pady=5)

tk.Label(window, text="Email", font=("Montserrat", 12, "bold")).pack()
email_entry = tk.Entry(window, width=30)
email_entry.pack(pady=5)

tk.Label(window, text="Choose A Car", font=("Montserrat", 12, "bold")).pack()

car = tk.StringVar()
car.set("Mercedes")

tk.OptionMenu(
    window,
    car,
    "Mercedes",
    "Toyota",
    "Ford",
    "Honda",
    "BMW",
    "Volkswagen",
    "Nissan"
).pack(pady=5)

tk.Label(window, text="Engine Type (V2-10)", font=("Montserrat", 12, "bold")).pack()

engine_type = tk.StringVar()
engine_type.set("V2")

tk.Radiobutton(window, text="V2",
               variable=engine_type, value="V2").pack()

tk.Radiobutton(window, text="V3",
               variable=engine_type, value="V3").pack()

tk.Radiobutton(window, text="V4",
               variable=engine_type, value="V4").pack()

tk.Radiobutton(window, text="V5",
               variable=engine_type, value="V5").pack()

tk.Radiobutton(window, text="V6",
               variable=engine_type, value="V6").pack()

tk.Radiobutton(window, text="V8",
               variable=engine_type, value="V8").pack()

tk.Radiobutton(window, text="V10",
               variable=engine_type, value="V10").pack()

def register():
    name = name_entry.get()
    age = age_entry.get()
    email = email_entry.get()

    if name == "" or age == "" or email == "":
        result.config(text="Please Fill In All Details!")
    else:
        result.config(
            text="Registration Successful!/n"
            + name + " registered for "
            +car.get()
        )

def clear():
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    result.config(text="")

tk.Button(window, text="Register",
          command=register,
          width=15).pack(pady=15)

tk.Button(window, text="Clear",
          command=clear,
          width=15).pack()

result = tk.Label(window, text="",
                  font=("Arial", 11))
result.pack(pady=20)

window.mainloop()