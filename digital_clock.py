import tkinter as tk
import time

window=tk.Tk()
window.title("Digital Clock")
window.geometry("250x150")
window.config(bg="white")

def update_clock():
    current_time=time.strftime("%H:%M:%S")
    clock_label.config(text=current_time)
    window.after(1000,update_clock)

clock_label=tk.Label(window,font=("Arial",15,"bold"),bg="white")
clock_label.pack(pady=50)

update_clock()

window.mainloop()