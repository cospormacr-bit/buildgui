from tkinter import *

top = Tk()
top.title("Login Me")
top. geometry("450x300")
top.config(background="grey")

# the label for the user_name
user_name = Label(top,
                  text="Username").place(x=40,
                                         y=60)

# the label for user_password
user_password = Label(top,
                      text="Password").place(x=40,
                                             y=100)

submit_button = Button(top,
                       text="Submit").place(x=160,
                                            y=145)

user_name_input_area = Entry(top,
                             width=30).place(x=110,
                                             y=60)

user_password_entry_area = Entry(top,show='*',
                                width=30).place(x=110,
                                                y=100)

top.mainloop()