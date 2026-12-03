from tkinter import *

top = Tk()
top.title("Job Application")
top. geometry("375x400")
top.config(background="grey")

# the label for the user_name
user_name = Label(top,
                  text="Name").place(x=10,
                                         y=60)

# the label for user_password
user_skills = Label(top,
                      text="Skills You Have Developed").place(x=10,
                                             y=100)

user_job = Label(top,
                      text="What Role Do You Want").place(x=10,
                                             y=150)

submit_button = Button(top,
                       text="Submit").place(x=160,
                                            y=350)

user_pay = Label(top,
                      text="How Much Pay Needed").place(x=10,
                                             y=200)

user_name_input_area = Entry(top,
                             width=30).place(x=75,
                                             y=60)

user_skills_entry_area = Entry(top,
                                width=30).place(x=185,
                                                y=100)

user_job_input_area = Entry(top,
                             width=30).place(x=170,
                                             y=150)

user_pay_entry_area = Entry(top,
                                width=30).place(x=170,
                                                y=200)

title_name = Label(top,
                  text="Job Application").place(x=60,
                                         y=10)

top.mainloop()