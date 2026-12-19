#Import Modules
from tkinter import *
from tkinter import messagebox

#App Window Configs
app = Tk()
app.geometry("700x800")
app.resizable(width=False,height=False)
app.title("Registration Form")

#Labels and Inputs
Label(app,text="Please fill out the form below with your information:").pack()

#first name
Label(app,text="First Name :").pack()
first_name = Entry(app)
first_name.pack()

#last name
Label(app,text="Last Name :").pack()
last_name = Entry(app)
last_name.pack(0)

#national id
Label(app,text="National ID :").pack()
national_id = Entry(app)




if __name__ == "__main__":
    app.mainloop()