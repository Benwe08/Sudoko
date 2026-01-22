
from tkinter import *

window = Tk()
window.title("Rechner")
i = 0
Nummer = [' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ']
zahleingabe = 0


eingabe = ''

def jo(i):
    global zahleingabe
    global eingabe
    global Nummer
    eingabe = i
    print (eingabe)
    print(zahleingabe)
    print(Nummer)
    Nummer.pop(eingabe)
    Nummer.insert(eingabe,zahleingabe)
    Tabelle()

def zahl(u):
    global zahleingabe
    zahleingabe = u + 1

def Tabelle():
    spalte = 0
    zeile = 0
    global eingabe
    global i
    global zahleingabe
    global Nummer
    luecke = 0

    for i in range(len(Nummer)):
        if spalte == 11:
            luecke = 0
            spalte = 0
            zeile += 1




        if luecke == 3:
            label = Label(
                text='',
                relief="flat",
                width=0,
                height=3,
                borderwidth=0,
                bg="black",
                fg="black",
                font=('arial', 15)
            )
            label.grid(row=zeile, column=spalte, padx="0", pady="0")
            spalte += 1
            luecke = 0

        btn = Button(
                text=Nummer[i],
                relief="solid",
                width=6,
                height=3,
                borderwidth=1,
                bg="white",
                fg="black",
                font=('arial',15),
                command =lambda i=i: jo(i)
        )
        btn.grid(row=zeile, column=spalte, padx="0", pady="0")
        spalte += 1
        luecke += 1
        if spalte == 11:
            luecke = 0
            spalte = 0
            zeile += 1

   # for u in range(9):
   #     ebtn = Button(
   #         text=u + 1,
   #         relief="solid",
   #         width=6,
   #         height=3,
   #         borderwidth=1,
   #         bg="red",
   #         fg="white",
   #         font=('arial', 15),
   #         command=lambda u=u: zahl(u)
   #     )
   #     ebtn.grid(row=zeile, column=spalte, padx="0.1", pady="0.1")
   #     spalte += 1

    window.mainloop()


Tabelle()