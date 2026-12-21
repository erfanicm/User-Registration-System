#Import Modules
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import sqlite3
import country_lists

#app window configs
app = Tk()
app.geometry("900x1000")
app.resizable(width=False,height=False)
app.title("User-Registration-System")

#variable for inputs
entrys = []

#labels and inputs
Label(app,text="Please fill out the form below with your information:",font=("Arial",20)).grid(row=0,column=0,columnspan=3,pady=10)

#first name
Label(app,text="First Name :",font=("Arial",15)).grid(row=1,column=0,pady=10)
first_name = Entry(app,font=("Arial",15))
first_name.grid(row=1,column=1,pady=10)
entrys.append(first_name)

#last name
Label(app,text="Last Name :",font=("Arial",15)).grid(row=2,column=0,pady=10)
last_name = Entry(app,font=("Arial",15))
last_name.grid(row=2,column=1,pady=10)
entrys.append(last_name)

#country lists
country_lists = country_lists.country_lists
#country
Label(app,text="Country :",font=("Arial",15)).grid(row=3,column=0,pady=10)
country_menu = ttk.Combobox(app,values=country_lists,state="readonly",font=15)
country_menu.grid(row=3,column=1,pady=10)

#national id
Label(app,text="National ID :",font=("Arial",15)).grid(row=4,column=0,pady=10)
national_id = Entry(app,font=("Arial",15))
national_id.grid(row=4,column=1,pady=10)
entrys.append(national_id)

#email
Label(app,text="Email :",font=("Arial",15)).grid(row=5,column=0,pady=10)
email = Entry(app,font=("Arial",15))
email.grid(row=5,column=1,pady=10)
entrys.append(email)

#mobile number
Label(app,text="Mobile Number :",font=("Arial",15)).grid(row=6,column=0,pady=10)
mobile_number = Entry(app,font=("Arial",15))
mobile_number.grid(row=6,column=1,pady=10)
entrys.append(mobile_number)

#gender
Label(app,text="Gender :",font=("Arial",15)).grid(row=7,column=0,pady=10)
gender = IntVar(value="1")
gender1 = Radiobutton(app,text="Male",variable=gender,value=1,font=("Arial",15))
gender2 = Radiobutton(app,text="Female",variable=gender,value=2,font=("Arial",15))
gender1.grid(row=7,column=1,pady=10)
gender2.grid(row=7,column=2,pady=10)

#sonnecting to the database & creating tables and database settings
connection = sqlite3.connect('users.db')
cursor = connection.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT,first_name TEXT,last_name TEXT,national_id TEXT,email TEXT,mobile_number TEXT,gender INTEGER,country TEXT)")
connection.commit()

#main func
def main_def():

    #receiving input data
    fname = first_name.get()
    lname = last_name.get()
    n_id = national_id.get()
    e_m = email.get()
    m_n = mobile_number.get()
    gn = gender.get()
    c_m = country_menu.get()
    country_menu.set("")

    #uniqueness validation
    #national id
    cursor.execute("SELECT * FROM users WHERE national_id = ?",(n_id,))
    result = cursor.fetchone()
    if result is not None:
        if n_id == result[3]:
            messagebox.showerror("Registration Failed","This National ID number is already registered.")
            return

    #email
    cursor.execute("SELECT * FROM users WHERE email = ?",(e_m,))
    result2 = cursor.fetchone()
    if result2 is not None:
        if result2[4] == e_m:
            messagebox.showerror("Registration Failed","This Email is already registered.")
            return
    
    #mobile number
    cursor.execute("SELECT * FROM users WHERE mobile_number = ?",(m_n,))
    result3 = cursor.fetchone()
    if result3 is not None:
        if m_n == result3[5]:
            messagebox.showerror("Registration Failed","This Mobile number is already registered.")
            return

    #verification of information
    if len(n_id) != 10 :
        messagebox.showerror("Formatting error","The national ID must not be less than 10 digits. Please try again.")
        return
    
    if fname[0].isupper() != True or lname[0].isupper() != True:
        messagebox.showerror("Formatting error","The first letters of the first and last name must be capitalized. Please try again.")
        return

    if e_m == "" or m_n == "" or c_m == "":
        messagebox.showerror("Formatting error","None of the fields should be left empty. Please fill in all the fields.")
        return

    #adding data to the database
    cursor.execute("INSERT INTO users (first_name, last_name, national_id, email, mobile_number, gender, country) VALUES (?, ?, ?, ?, ?, ?, ?)", (fname, lname, n_id, e_m, m_n, gn, c_m))
    connection.commit()

    #clearing inputs
    for x in entrys:
        x.delete(0,END)

    #successful message
    messagebox.showinfo("Success","Your information has been successfully registered.")


#sumbit butoon
Button(app,text="Sumbit",font=("Arial",15),command=main_def).grid(row=8,column=0,columnspan=3,pady=10)


#searching in database
Label(app,text="Serch in Database :",font=("Arial",20)).grid(row=9,column=0,pady=20)

#search by
Label(app,text="Search By :",font=("Arial",15)).grid(row=10,column=0,pady=10)
filds = ["National ID"]
fild = ttk.Combobox(app,values=filds,state="readonly",font=15)
fild.grid(row=10,column=1,pady=10)

#search value
Label(app,text="Value :",font=("Arial",15)).grid(row=11,column=0,pady=15)
search_value = Entry(app,font=("Arial",15))
search_value.grid(row=11,column=1)
entrys.append(search_value)

def search_db():

    if fild.get() == "National ID":
        #search
        cursor.execute("SELECT * FROM users WHERE national_id = ?",(search_value.get(),))
        result = cursor.fetchone()

        Label(app,text="Search Result :",font=("Arial",20)).grid(row=13,column=0,pady=15)
        Label(app,text=f"Full Name : {result[1]} {result[2]}",font=("Arial",15)).grid(row=14,column=0,pady=15)
        Label(app,text=f"National ID : {result[3]}",font=("Arial",15)).grid(row=14,column=1,pady=15)
        Label(app,text=f"Email : {result[4]}",font=("Arial",15)).grid(row=15,column=0,pady=15)
        Label(app,text=f"Mobile Number : {result[5]}",font=("Arial",15)).grid(row=15,column=1,pady=15)

        if result[6] == 1:
            Label(app,text=f"Gender : Male",font=("Arial",15)).grid(row=16,column=0,pady=15)
        elif result[6] == 2:
            Label(app,text=f"Gender : Female",font=("Arial",15)).grid(row=16,column=0,pady=15)

        Label(app,text=f"Country : {result[7]}",font=("Arial",15)).grid(row=16,column=1,pady=15)

    #clearing inputs
    for x in entrys:
        x.delete(0,END)


#search button
Button(app,text="Search",command=search_db,font=("Arial",15)).grid(row=12,column=1)



if __name__ == "__main__":
    app.mainloop()
