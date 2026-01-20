import tkinter
bg=tkinter.Tk()
bg.config(bg="blue")
bg.geometry('600x200')
def button_pressed():
    kg=input.get()
    
lab1=tkinter.Label(bg,text="enter weight in kg",bg='white')
lab2=tkinter.Label(bg,text="grams",bg='white')
lab3=tkinter.Label(bg,text="pounds",bg='white')
lab4=tkinter.Label(bg,text="ounces",bg='white')
input=tkinter.Entry(bg)
aws1=tkinter.Label(bg,text="",bg='white')
aws2=tkinter.Label(bg,text="",bg='white')
aws3=tkinter.Label(bg,text="",bg='white')
but=tkinter.Button(bg,text='convert',bg='white',command=button_pressed)
lab1.grid(row=1,column=1)
lab2.grid(row=2,column=1)
lab3.grid(row=2,column=2)
lab4.grid(row=2,column=3)
input.grid(row=1,column=2)
aws1.grid(row=3, column=1)
aws2.grid(row=3, column=2)
aws3.grid(row=3, column=3)
but.grid(row=1, column=3)


bg.mainloop()