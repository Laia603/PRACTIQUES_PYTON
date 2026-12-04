
from tkinter import *

ventana = Tk()
ventana.title("Dades personals")
ventana.config(bg="lightblue")

pantalla = Frame(ventana, width=500, height=250, bg="white")
pantalla.pack(padx=10, pady=10)

Label(pantalla, text="Nom:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
Entry(pantalla).grid(row=0, column=1, padx=5, pady=5)

Label(pantalla, text="Cognoms:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
Entry(pantalla).grid(row=1, column=1, padx=5, pady=5)

Label(pantalla, text="Edat:").grid(row=2, column=0, sticky="w", padx=5, pady=5)
Entry(pantalla).grid(row=2, column=1, padx=5, pady=5)

Label(pantalla, text="Ciutat:").grid(row=3, column=0, sticky="w", padx=5, pady=5)
Entry(pantalla).grid(row=3, column=1, padx=5, pady=5)

ventana.mainloop()