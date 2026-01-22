import random
Z = -1
item = 0
Zahlcheck = 1
weiter = 1
Zahl = 0
Waagrecht = 1
Senkrecht = 1
Zahlen = [1,2,3,4,5,6,7,8,9]
Ordnungszahl = 9
Überprüfung = 0
Richtig = 0
Vorgabe = []
P = 1

def waagrechtcheck(Ordnungszahl, Zahl, Zahlen):
    w1 = [9,18,27,36,45,54,63,72,81]
    w2 = [10,19,28,37,46,55,64,73,82]
    w3 = [11,20,29,38,47,56,65,74,83]
    w4 = [12,21,30,39,48,57,66,75,84]
    w5 = [13,22,31,40,49,58,67,76,85]
    w6 = [14,23,32,41,50,59,68,77,86]
    w7 = [15,24,33,42,51,60,69,78,87]
    w8 = [16,25,34,43,52,61,70,79,88]
    w9 = [17,26,35,44,53,62,71,80,89]

    if Ordnungszahl in w1:
        Waage = 0
    elif Ordnungszahl in w2:
        Waage = 1
    elif Ordnungszahl in w3:
        Waage = 2
    elif Ordnungszahl in w4:
        Waage = 3
    elif Ordnungszahl in w5:
        Waage = 4
    elif Ordnungszahl in w6:
        Waage = 5
    elif Ordnungszahl in w7:
        Waage = 6
    elif Ordnungszahl in w8:
        Waage = 7
    elif Ordnungszahl in w9:
        Waage = 8

    wchek = 9
    wchek = Waage + wchek
    for i in range (10):
        checkzahl = Zahlen[wchek:wchek + 1]
        if checkzahl.count(Zahl) == 0:
            check = 1
            wchek = wchek + 9
        else:
            check = 2
            return (check)
    return(check)
def feldcheck(Zahl, Zahlen, Ordnungszahl):
    f1 = [9,10,11,18,19,20,27,28,29]
    f2 = [12,13,14,21,22,23,30,31,32]
    f3 = [15,16,17,24,25,26,33,34,35]
    f4 = [36,37,38,45,46,47,54,55,56]
    f5 = [39,40,41,48,49,50,57,58,59]
    f6 = [42,43,44,51,52,53,60,61,62]
    f7 = [63,64,65,72,73,74,81,82,83]
    f8 = [66,67,68,75,76,77,84,85,86]
    f9 = [69,70,71,78,79,80,87,88,89]
    if Ordnungszahl in f1:
        fchek = 9
    elif Ordnungszahl in f2:
        fchek = 12
    elif Ordnungszahl in f3:
        fchek = 15
    elif Ordnungszahl in f4:
        fchek = 36
    elif Ordnungszahl in f5:
        fchek = 39
    elif Ordnungszahl in f6:
        fchek = 42
    elif Ordnungszahl in f7:
        fchek = 63
    elif Ordnungszahl in f8:
        fchek = 66
    elif Ordnungszahl in f9:
        fchek = 69

    for i in range(3):
        fcheckzahl = Zahlen[fchek:fchek + 3]
        if fcheckzahl.count(Zahl) == 0:
            fcheck = 1
            fchek = fchek + 9
        else:
            fcheck = 2
            return(fcheck)
    return(fcheck)
def senkcheck(Ordnungszahl,Zahl,Zahlen):
    if Ordnungszahl <= 17:
        Senke = 9
    elif Ordnungszahl <= 26:
        Senke = 18
    elif Ordnungszahl <= 35:
        Senke = 27
    elif Ordnungszahl <= 44:
        Senke = 36
    elif Ordnungszahl <= 53:
        Senke = 45
    elif Ordnungszahl <= 62:
        Senke = 54
    elif Ordnungszahl <= 71:
        Senke = 63
    elif Ordnungszahl <= 80:
        Senke = 72
    elif Ordnungszahl <= 89:
        Senke = 81

    checkzahl = Zahlen[Senke:Senke + 9]
    if checkzahl.count(Zahl) == 0:
        check = 1
    else:
        check = 2
    return(check)



print('Sudoku wird geladen: ')

while Überprüfung or Ordnungszahl != 90:
    if Überprüfung == 89:
        Überprüfung = 0
        Zahl = 0
        Waagrecht = 1
        Senkrecht = 1
        Zahlen = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        Ordnungszahl = 9
        Ausgabe1 = 9
        Ausgabe2 = 18
    if Ordnungszahl != 90:
        Überprüfung = Überprüfung + 1
        if Waagrecht == 10:
            Waagrecht = 1
            Senkrecht = Senkrecht + 1
        Zahl = random.randint(1,9)
        if Zahlen.count(Zahl) == Senkrecht:
            waagrechtchecke = waagrechtcheck(Ordnungszahl, Zahl, Zahlen)
            if waagrechtchecke == 1:
                feldchecke = feldcheck(Zahl, Zahlen, Ordnungszahl)
                if feldchecke == 1:
                    Überprüfung = 0
                    Zahlen.insert(Ordnungszahl, Zahl)
                    Ordnungszahl = Ordnungszahl + 1
                    Waagrecht = Waagrecht + 1
                    continue
                elif feldchecke == 2:
                    continue
            elif waagrechtchecke == 2:
                continue
        elif Zahlen.count(Zahl) == Senkrecht + 1:
                continue
        Ordnungszahl = Ordnungszahl + 1
        Waagrecht = Waagrecht + 1
    else:
        continue
ferZahlen = Zahlen
Zahlen = ['x','x','x','x','x','x','x','x','x',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ',' ']
while P != 40:
    Zahlcheck = 1
    AnzeigeFeld = random.randint(9,89)
    if Vorgabe.count(AnzeigeFeld) == 0:
        P += 1
        Vorgabe.append(AnzeigeFeld)
        AnzeigZahl = ferZahlen[AnzeigeFeld:AnzeigeFeld + 1]
        for l in range(10):
            if AnzeigZahl.count(Zahlcheck) == 1:
                Zahlcheck = Zahlcheck
            else:
                Zahlcheck += 1
    else:
        continue
    Zahlen.pop(AnzeigeFeld)
    Zahlen.insert(AnzeigeFeld,Zahlcheck)



def check():
    global eingabe
    global Richtig
    global Zahlen
    global zahleingabe

    if Zahlen.count(' ') == 0:
        Richtig = 1
        return(2)


    Feldzahl = eingabe
    if Vorgabe.count(Feldzahl) != 0:
        print('FEHLER!!\nDieses Feld lässt sich nicht bearbeiten')
        return (2)
    else:
        Einzahl = zahleingabe
        Ordnungszahl = Feldzahl
        waagrechtchecke = waagrechtcheck(Ordnungszahl, Einzahl, Zahlen)
        if waagrechtchecke == 1:
            feldchecke = feldcheck(Einzahl, Zahlen, Ordnungszahl)
            if feldchecke == 1:
                senkchecke = senkcheck(Ordnungszahl, Einzahl, Zahlen)
                if senkchecke == 1:
                    Zahlen.pop(Ordnungszahl)
                    Zahlen.insert(Ordnungszahl, Einzahl)
                    return(1)
                elif senkchecke == 2:
                    print('Passt nicht1')
                    return(2)
            elif feldchecke == 2:
                print('Passt nicht2')
                return(2)
        elif waagrechtchecke == 2:
            print('Passt nicht3')
            return(2)



from tkinter import *

window = Tk()
window.title("Rechner")
i = 0

zahleingabe = 0


eingabe = ''

def jo(i):
    global zahleingabe
    global eingabe
    global Zahlen
    eingabe = i + 9
    print (eingabe)
    print(zahleingabe)
    print(Zahlen)
    checker = check()
    if checker == 2:
        zahleingabe = 'nein'
    else:
        zahleingabe = zahleingabe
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

    for i in range(len(Zahlen)- 9):
        if spalte == 9:
            spalte = 0
            zeile += 1

        if i == eingabe:
            label = Label(
                text=Zahlen[i + 9],
                relief="flat",
                width=6,
                height=3,
                borderwidth=0,
                bg="white",
                fg="black",
                font=('arial', 15)
            )
            label.grid(row=zeile, column=spalte, padx="0", pady="0")

        else:
            btn = Button(
                    text=Zahlen[i + 9],
                    relief="solid",
                    width=6,
                    height=3,
                    borderwidth=1,
                    bg="white",
                    fg="black",
                    font=('arial',15),
                    command =lambda i=i: jo(i)
            )
            btn.grid(row=zeile, column=spalte, padx="0.1", pady="0.1")
        spalte += 1
        if spalte == 9:
            spalte = 0
            zeile += 1

    for u in range(9):
        ebtn = Button(
            text=u + 1,
            relief="solid",
            width=6,
            height=3,
            borderwidth=1,
            bg="red",
            fg="white",
            font=('arial', 15),
            command=lambda u=u: zahl(u)
        )
        ebtn.grid(row=zeile, column=spalte, padx="0.1", pady="0.1")
        spalte += 1

    window.mainloop()


Tabelle()




input('GLÜCKWUNSCH!!\nDu hast das Sudoku gelöst!!\nENTER Taste drücken zum beenden')