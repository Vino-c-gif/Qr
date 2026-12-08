from tkinter import *


def layar2():
    window2 = Toplevel(root)
    window2.title("Konversi Suhu C to F")
    window2.geometry("300x220")
    def count():
        hap=mmo.get()
        hit=int(hap)
        lagi=(hit * 9/5) +32
        hasil2.config(text=f"{lagi} F")
    mmo = Entry(window2, font=("arial", 9))
    mmo.place(x=80, y=40)
    btn = Button(window2, text="Tap in Here",command=count)
    btn.place(x=110, y=70)
    hasil = Label(window2, text="konverensi", font=("Arial", 11,))
    hasil.place(x=110, y=10)
    hasil2 = Label(window2, text="******", font=("Arial",11,))
    hasil2.place(x=10, y=100)



def layar3():
    window3 = Toplevel(root)
    window3.title("Konversi Suhu C To F")
    window3.geometry("300x220")
    def count():
        hap=mmo.get()
        hit=float(hap)
        lagi=(hit -32) * 5/9
        hasil2.config(text=f"{lagi} C")
    mmo = Entry(window3, font=("arial", 9))
    mmo.place(x=80, y=40)
    btn = Button(window3, text="Tap in Here",command=count)
    btn.place(x=110, y=70)
    hasil = Label(window3, text="konverensi", font=("Arial", 11,))
    hasil.place(x=110, y=10)
    hasil2 = Label(window3, text="******", font=("Arial",11,))
    hasil2.place(x=10, y=100)


root = Tk()
root.title("Window Utama")
root.geometry("300x200")
btn = Button(root, text="C to F", command=layar2)
btn.place(x=10, y=20)
btn2 = Button(root, text="F to C ", command=layar3)
btn2.place(x=10, y=80)

root.mainloop()