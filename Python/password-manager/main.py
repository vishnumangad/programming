from tkinter import *
from tkinter import messagebox
from random  import choice, randint, shuffle
import json
def pass_generate():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
    password_letters=[choice(letters) for _ in range(randint(8, 10))]
    password_symbols=[choice(symbols) for _ in range(randint(2, 4))]
    password_numbers=[choice(numbers) for _ in range(randint(2, 4))]
    password_list = password_letters+password_numbers+password_symbols
    shuffle(password_list)
    password="".join(password_list)
    password_value.insert(0, password)
def save():
    website=input_val.get()
    email=em_us_val.get()
    password=password_value.get()
    new_data={
        website:{
            "email":email,
            "password":password
        }
    }
    if len(website)==0 or len(password)==0:
        messagebox.showinfo(title="Empty fields found!",message="Please do not leave any fields empty!")
    else:    
        is_ok=messagebox.askokcancel(title=website, message=f"The values you entered are:\n Email:{email}\n Password:{password}\n Is it OK to save it?")
        if is_ok:
            try:
                with open('data.json','r') as data_file:
                    data= json.load(data_file)
            except FileNotFoundError:
                with open('data.json','w') as data_file:
                    json.dump(new_data, data_file, indent=4)
            else:
                data.update(new_data)
                with open('data.json','w') as data_file:
                    json.dump(data, data_file, indent=4)
            finally:
                input_val.delete(0, END)
                password_value.delete(0, END)
def find_password():
    website=input_val.get()
    try:
        with open('data.json') as data_file:
            data=json.load(data_file)
    except FileNotFoundError:
        messagebox.showinfo(title='Error!',message="No data file was found!")
    else:
        if website in data:
            email=data[website]['email']
            password=data[website]['password']
            messagebox.showinfo(title=website, message=f"Email:{email}\nPassword:{password}")
        else:
            messagebox.showinfo(title="Error!", message=f"No details found for {website}!")
window=Tk()
window.title("Password Manager")
window.config(padx=20, pady=20)
canvas=Canvas(width=200, height=200, highlightthickness=0)
icon=PhotoImage(file='logo.png')
canvas.create_image(80,100, image=icon)
canvas.grid(column=1, row=0)
input_text=Label(text="Website:",font=('Arial',10))
input_text.grid(column=0, row=1)
input_val=Entry(width=25)
input_val.grid(column=1, row=1)
input_val.focus()
search_btn=Button(text="Search",width=10,command=find_password)
search_btn.grid(column=2, row=1)
em_us=Label(text="Email/Username:",font=('Arial',10))
em_us.grid(column=0, row=2)
em_us_val=Entry(width=38)
em_us_val.grid(column=1, row=2, columnspan=2)
em_us_val.insert(0, "test@gmail.com")
password_txt=Label(text="Password:",font=('Arial',10))
password_txt.grid(column=0, row=3)
password_value=Entry(width=25)
password_value.grid(column=1,row=3)
generate_button=Button(text="Generate",width=10, command=pass_generate)
generate_button.grid(column=2, row=3)
add_button=Button(text="Add",width=30 ,command=save)
add_button.grid(column=1, row=4, columnspan=2)
window.mainloop()