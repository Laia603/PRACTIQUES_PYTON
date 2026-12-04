
from tkinter import *

ventana = Tk()
ventana.title("Pràctica P1")
ventana.geometry("700x500")

# Frame on es crearan els elements
pantalla = Frame(ventana, bg="white", bd=2, relief="solid")
pantalla.pack(fill="both", expand=True, padx=10, pady=10)

elements = []
fila = 0

def afegir_label():
    global fila
    lbl = Label(pantalla, text="Nova etiqueta")
    lbl.grid(row=fila, column=0, padx=5, pady=5)
    elements.append(lbl)
    fila += 1

def afegir_entry():
    global fila
    ent = Entry(pantalla)
    ent.grid(row=fila, column=0, padx=5, pady=5)
    elements.append(ent)
    fila += 1

def afegir_text():
    global fila
    txt = Text(pantalla, width=25, height=4)
    txt.grid(row=fila, column=0, padx=5, pady=5)
    elements.append(txt)
    fila += 1

def afegir_boto():
    global fila
    boto = Button(pantalla, text="Nou botó")
    boto.grid(row=fila, column=0, padx=5, pady=5)
    elements.append(boto)
    fila += 1


def color_groc():
    for e in elements:
        try:
            e.config(bg="yellow")
        except:
            pass

def color_verd():
    for e in elements:
        try:
            e.config(bg="lightgreen")
        except:
            pass

def lletra_gran():
    for e in elements:
        try:
            e.config(font=("Arial", 14, "bold"))
        except:
            pass


FrameBotons = Frame(ventana)
FrameBotons.pack(pady=10)

Button(FrameBotons, text="Afegir Label",
       command=afegir_label).grid(row=0, column=0, padx=5)

Button(FrameBotons, text="Afegir Entry",
       command=afegir_entry).grid(row=0, column=1, padx=5)

Button(FrameBotons, text="Afegir Text",
       command=afegir_text).grid(row=0, column=2, padx=5)

Button(FrameBotons, text="Afegir Botó",
       command=afegir_boto).grid(row=0, column=3, padx=5)

Button(FrameBotons, text="Color Groc",
       command=color_groc).grid(row=1, column=0, padx=5, pady=5)

Button(FrameBotons, text="Color Verd",
       command=color_verd).grid(row=1, column=1, padx=5, pady=5)

Button(FrameBotons, text="Lletra Gran",
       command=lletra_gran).grid(row=1, column=2, padx=5, pady=5)

ventana.mainloop()