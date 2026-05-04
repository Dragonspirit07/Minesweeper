import tkinter.messagebox
from tkinter import *
from random import *
import sys

sys.setrecursionlimit(10**6)
window=Tk()
window.title("Campo minato")
bombe_create=False
r=14
c=18
bombe=40
griglia=[]
celle_da_scoprire=0
colour=["#aad751", "#a2d149", "#e5c29f", "#d7b899"]
diff="Medio"
direzioni = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
score = 0
tik=False
ScoreL = Label(window, text = score, bg="green", height=2, width=10, font="5", relief="sunken", borderwidth=4)

def main(n1,n2,n3):
    for widget in window.winfo_children():
        widget.grid_forget()
    global bombe, r, c, bombe_create, griglia, celle_da_scoprire, tik, score
    r=n1
    c=n2
    bombe=n3
    bombe_create=False
    griglia=[]
    celle_da_scoprire=0
    score=0
    ScoreL.configure(text=score)
    tik=False
    menu()
    crea_mappa(r,c)
    crea_bombe(bombe,r,c)
    conta_bombe()

def menu():
    tendina = Menu(window)
        
    difficolta_menu = Menu(tendina, tearoff=0)
    difficolta_menu.add_command(label="Facile", command=lambda: difficolta("Facile"))
    difficolta_menu.add_command(label="Medio", command=lambda: difficolta("Medio"))
    difficolta_menu.add_command(label="Difficile", command=lambda: difficolta("Difficile"))

    tendina.add_cascade(label=diff, menu=difficolta_menu)
    window.config(menu=tendina)

def difficolta(difficolta):
    global diff
    if difficolta == "Facile":
        diff="Facile"
        main(8, 10, 10)  
    elif difficolta == "Medio":
        diff="Medio"
        main(14, 18, 40) 
    elif difficolta == "Difficile":
        diff="Difficile"
        main(18, 22, 80)

def update(score):
    if tik:
        score +=1
        ScoreL.configure(text=score)
        window.after(1000, update, score)

def crea_mappa(righe,colonne):
    tmp=0
    global celle_da_scoprire
    celle_da_scoprire=righe*colonne-bombe
    for r in range(righe):
        griglia.append([])
        tmp+=1
        for c in range(colonne):
            tmp+=1
            btn= Button(window, width = 4, height = 2, bg= colour[tmp%2], highlightthickness=0, bd=0, relief="flat")
            btn.grid(row = r, column = c) 
            btn.bind("<Button-1>",scopri)
            btn.bind("<Button-3>",bandierina)
            dict={"bottone": btn,
                 "etichetta": 0,
                "scoperta": False
                }
            griglia[r].append(dict)
    ScoreL.grid(row=r+1,columnspan=colonne)
    Button(window, width = 10, height = 2, text="reset", bg= "green",command=lambda: main(righe,colonne,bombe), font="5").grid(row=r+2,columnspan=colonne)
    
    
def crea_bombe(bombe,x,y):
    posizionate=0
    while bombe != posizionate:
        r1= randrange(r)
        c1= randrange(c)
        if griglia[r1][c1]["etichetta"] != -1 and (r1!=x or c1!=y) :
            griglia[r1][c1]["etichetta"] = -1
            posizionate+=1

def scopri_cella(x,y):
    global celle_da_scoprire, tik
    griglia[x][y]["bottone"].config(text=griglia[x][y]["etichetta"])
    griglia[x][y]["scoperta"]=True
    match griglia[x][y]["etichetta"]:
        case -1:
            griglia[x][y]["bottone"].config(text="💣")
        case 0:
            griglia[x][y]["bottone"].config(text="")
        case 1:
            griglia[x][y]["bottone"].config(fg="blue")
        case 2:
            griglia[x][y]["bottone"].config(fg="green")
        case 3:
            griglia[x][y]["bottone"].config(fg="red")
        case 4:
            griglia[x][y]["bottone"].config(fg="purple")
        case 5:
            griglia[x][y]["bottone"].config(fg="orange")
        case 6:
            griglia[x][y]["bottone"].config(fg="sky blue")
        case 7:
            griglia[x][y]["bottone"].config(fg="black")
        case 8:
            griglia[x][y]["bottone"].config(fg="grey")
    if griglia[x][y]["etichetta"]==-1:
        griglia[x][y]["bottone"].config(bg="red")
        tik=False
        tkinter.messagebox.showerror("Hai perso!","Hai perso Cadel Evans è deluso da te!")
    else:
        if x%2==1:
             griglia[x][y]["bottone"].config(bg= colour[(y+1)%2+2])
        else:
            griglia[x][y]["bottone"].config(bg= colour[y%2+2])
        celle_da_scoprire-=1
        if celle_da_scoprire==0:
            tik=False
            tkinter.messagebox.showinfo("Hai vinto!","Hai vinto Cadel Evans è fiero di te!")
    if griglia[x][y]["etichetta"]==0:
        righe=len(griglia)
        colonne=len(griglia[0])
        if x > 0 and y > 0 and griglia[x-1][y-1]["scoperta"] == False:
            scopri_cella(x-1, y-1)
        if x > 0 and griglia[x-1][y]["scoperta"] == False:
            scopri_cella(x-1,y)
        if x > 0 and y < colonne-1 and griglia[x-1][y+1]["scoperta"] == False:
            scopri_cella(x-1, y+1)
        if y > 0 and griglia[x][y-1]["scoperta"] == False:
             scopri_cella(x,y-1)
        if y < colonne - 1 and griglia[x][y+1]["scoperta"] == False:
            scopri_cella(x,y+1)
        if x < righe-1 and y > 0 and griglia[x+1][y-1]["scoperta"] == False:
            scopri_cella(x+1,y-1)
        if x < righe-1 and griglia[x+1][y]["scoperta"] == False:
            scopri_cella(x+1,y)
        if x < righe-1 and y < colonne-1 and griglia[x+1][y+1]["scoperta"] == False:
            scopri_cella(x+1,y+1)

def scopri(event):
    global bombe_create, tik
    x=event.widget.grid_info()["row"]
    y=event.widget.grid_info()["column"]
    if bombe_create==False:
        if griglia[x][y]["etichetta"] != 0: 
            sposta_bombe(x, y)
        window.after(1000, update, score)
        tik=True
        bombe_create=True
    if griglia[x][y]["bottone"]["text"]=="":
        scopri_cella(x,y)

def sposta_bombe(x, y):
    celle_proibite = [(x, y)] + [(x + dx, y + dy) for dx, dy in direzioni if 0 <= x + dx < r and 0 <= y + dy < c]
        
    bombe_spostate = 0
    for i in range(r):
        for j in range(c):
            if griglia[i][j]["etichetta"] == -1 and (i, j) in celle_proibite:
                griglia[i][j]["etichetta"] = 0
                bombe_spostate += 1

    while bombe_spostate > 0:
        r2 = randrange(r)
        c2 = randrange(c)
        if griglia[r2][c2]["etichetta"] != -1 and (r2, c2) not in celle_proibite:
            griglia[r2][c2]["etichetta"] = -1
            bombe_spostate -= 1

    conta_bombe() 

def conta_bombe():
    for i in range(r):
        for j in range(c):
            if griglia[i][j]['etichetta'] != -1:
                ctr = 0
                for dx, dy in direzioni:
                    ni, nj = i + dx, j + dy
                    if 0 <= ni < r and 0 <= nj < c and griglia[ni][nj]['etichetta'] == -1:
                        ctr += 1
                griglia[i][j]['etichetta'] = ctr

def bandierina(event):
    x=event.widget.grid_info()["row"]
    y=event.widget.grid_info()["column"]
    if griglia[x][y]["bottone"]["text"]=="🚩":
        griglia[x][y]["bottone"].config(text="")
    else:
        griglia[x][y]["bottone"].config(text="🚩")

main(14,18,40)
window.mainloop()