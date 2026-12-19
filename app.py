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





if __name__ == "__main__":
    app.mainloop()