import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
root = tk.Tk()
root.title('Denomination Counter')
root.configure(bg = 'light blue')
root.geometry('650x400')
upload = Image.open("imgbin-indian-rupee-money-banknote-indian-2000-rupee-note-rupee-indian-rupee-banknotes-TQYM9CzFchdi9qQ5QEEeA7dXg.jpg")
upload = upload.resize((300, 400))
image = ImageTk.PhotoImage(upload)
label = tk.Label(root, image=image, bg='light blue')
label.place(x=18, y=20)
label1 = tk.Label(root,
                  text="Hey There! Welcome to the denomination counter Application" ,
                  bg ='light blue')
label1.place(relx=0.5, y=340, anchor=tk.CENTER)
def msg():
    MsgBox = messagebox.showinfo(
        "Continue?", "Do you wish to proceed to caculate the denomenation count?")
    if MsgBox == 'Yes':
        topwin()
button1 = tk.Button(root,
                    text="Let's get started!",
                    command=msg,
                    bg='brown',
                    fg='white')
button1.place(x=260, y=360)
def topwin():
    top = tk.Toplevel()
    top.title("Denominations Calculator")
    top.configure(bg='light grey')
    top.geometry("600x350+50+50")
    label = tk.Label(top, text="Enter Total Amount", bg='light grey')
    entry = tk.Entry(top)
    lbl = tk.Label(top, text="Here are numbers fo notes for each denomination", bg='light grey')
    l1 = tk.Label(top, text='2000', bg='light grey')
    l2 = tk.Label(top, text='500', bg='light grey')
    l3 = tk.Label(top, text='100', bg='light grey')
    t1 = tk.Entry(top)
    t2 = tk.Entry(top)
    t3 = tk.Entry(top)
    def caculator():
        try:
            global amount
            amount = int(tk.Entry.get())
            note2000 = amount // 2000
            amount %= 2000
            note500 = amount // 500
            amount %= 500
            note100 = amount // 100
            t1.delete(0, tk.END)
            t1.delete(0, tk.END)
            t1.delete(0, tk.END)
            t1.insert(tk.END, str(note2000))
            t2.insert(tk.END, str(note500))
            t3.insert(tk.END, str(note100))
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number.")
    btn = tk.Button(top, text='Caculate', command=caculator, bg='brown', fg='white')
    label.place(x=230, y=50)
    entry.place(x=200, y=80)
    btn.place(x= 240, y=120)
    lbl.place(x=140, y=150)
    l1.place(x= 180, y=200)
    l2.place(x=180, y=230)
    l3.place(x= 180, y=260)
    t1.place(x= 180, y=200)
    t2.place(x=180, y=230)
    t3.place(x= 180, y=260)
    top.mainloop()
root.mainloop