#Import Modules
from tkinter import *
from tkinter import messagebox

#App Window Configs
app = Tk()
app.geometry("800x900")
app.resizable(width=False,height=False)
app.title("Registration Form")

#Labels and Inputs
Label(app,text="Please fill out the form below with your information:",font=("Arial",20)).pack()

#first name
Label(app,text="First Name :",font=("Arial",15)).pack()
first_name = Entry(app,font=("Arial",15))
first_name.pack()

#last name
Label(app,text="Last Name :",font=("Arial",15)).pack()
last_name = Entry(app,font=("Arial",15))
last_name.pack()

#national id
Label(app,text="National ID :",font=("Arial",15)).pack()
national_id = Entry(app,font=("Arial",15))
national_id.pack()

#mobile number
Label(app,text="Mobile Number :",font=("Arial",15)).pack()
mobile_number = Entry(app,font=("Arial",15))
mobile_number.pack()

#gender
Label(app,text="Gender :",font=("Arial",15))
gender = IntVar(value="1")
gender1 = Radiobutton(app,text="Male",variable=gender,value=1,font=("Arial",15))
gender2 = Radiobutton(app,text="Female",variable=gender,value=2,font=("Arial",15))
gender1.pack()
gender2.pack()

#get data func
def get_data():
    n_id = national_id.get() 
    while len(n_id) != 10 :
        messagebox.showerror("Formatting error","The national ID must not be less than 10 digits. Please try again.")
        return

    fname = first_name.get()
    lname = last_name.get()
    while fname[0].isupper() != True or lname[0].isupper() != True:
        messagebox.showerror("Formatting error","The first letters of the first and last name must be capitalized. Please try again.")
        return
    
#Butoon
Button(app,text="Submot",font=("Arial",15),command=get_data).pack()

if __name__ == "__main__":
    app.mainloop()