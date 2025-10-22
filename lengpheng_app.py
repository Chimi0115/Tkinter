from tkinter import*
window = Tk()
window.title("Lengpheng app")
window.configure(bg="#11224B")
window.geometry("400x600")
heading=Label(text="Welcome to lengpheng", bg="#F87B1B", fg="white", font=("arial",15))
heading.place(x=125,y=30)

subheading1=Label(text="Home", bg="#1BD7F8", fg="white")
subheading1.place(x=30,y=70)
subheading2=Label(text="About Us", bg="#1BD7F8", fg="white")
subheading2.place(x=80,y=70)
subheading3=Label(text="Courses", bg="#1BD7F8", fg="white")
subheading3.place(x=145,y=70)
subheading4=Label(text="Support", bg="#1BD7F8", fg="white")
subheading4.place(x=205,y=70)
heading=Label(text="Thank you for visiting!", bg="#F87B1B", fg="white")
heading.place(x=125,y=550)

email=Label(text="Enter Your Email", bg="#1BD7F8", fg="white")
email.place(x=30, y=120)

emailentry= Entry(window, width=20)
emailentry.place(x=150, y=200)

button1 = Button(window, text="Submit")
button1.place(x=185, y=230)
window.mainloop()